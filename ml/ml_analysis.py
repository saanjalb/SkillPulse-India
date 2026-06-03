"""
 – ML Engineer & Forecasting Lead
==========================================
Tasks:
  1. Time-series forecaster  : ARIMA (from scratch) + Prophet-style model
                                Metrics: RMSE, MAE, MAPE
  2. ML model developer       : Hot-skill classification (Random Forest + Logistic Regression)
                                Feature engineering + evaluation
  3. Statistical report writer: All results printed in structured form
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.metrics import (classification_report, confusion_matrix,
                              roc_auc_score, ConfusionMatrixDisplay,
                              accuracy_score, precision_score, recall_score, f1_score)
from sklearn.preprocessing import LabelEncoder, StandardScaler
import warnings, json, os
warnings.filterwarnings("ignore")

np.random.seed(42)
OUTPUT = "/home/claude/dsci/m3_outputs"
os.makedirs(OUTPUT, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# 0.  LOAD DATA
# ─────────────────────────────────────────────────────────────
df_jobs   = pd.read_csv("/home/claude/dsci/job_market_data_clean_final.csv")
df_trends = pd.read_csv("/home/claude/dsci/monthly_skill_trends.csv")

df_trends["month"] = pd.to_datetime(df_trends["month"])
df_trends = df_trends.sort_values("month").reset_index(drop=True)

print("=" * 65)
print("   – FORECASTING & ML ANALYSIS")
print("=" * 65)
print(f"\nJob postings loaded  : {len(df_jobs):,} rows × {df_jobs.shape[1]} columns")
print(f"Monthly trend data   : {len(df_trends)} months × {df_trends.shape[1]-1} skills")
print(f"Date range           : {df_trends['month'].min().strftime('%b %Y')} – {df_trends['month'].max().strftime('%b %Y')}")


# ─────────────────────────────────────────────────────────────
# PART 1 — TIME-SERIES FORECASTING
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  PART 1: TIME-SERIES FORECASTING")
print("=" * 65)

SKILLS_TO_FORECAST = ["Python", "Sql", "Aws", "Kubernetes", "Docker"]
TRAIN_N = 5   # train on first 5 months
TEST_N  = 2   # test on last 2 months


# ── Metrics helpers ──────────────────────────────────────────
def rmse(actual, pred): return np.sqrt(np.mean((actual - pred) ** 2))
def mae(actual, pred):  return np.mean(np.abs(actual - pred))
def mape(actual, pred):
    mask = actual != 0
    return np.mean(np.abs((actual[mask] - pred[mask]) / actual[mask])) * 100


# ═══════════════════════════════════════════════════════════════
# 1-A  ARIMA FROM SCRATCH  (numpy / pandas only)
# ═══════════════════════════════════════════════════════════════
"""
ARIMA(p, d, q) implementation:
  d = 1  → first-difference the series for stationarity
  p = 1  → one lagged AR term (OLS-estimated)
  q = 0  → no MA term (keeps implementation clean for short series)
  ⟹  ARIMA(1, 1, 0)

Training:
  - Difference the training series once
  - Fit AR(1) via OLS:  Δy_t = c + φ·Δy_{t-1} + ε
  - Forecast h steps ahead iteratively, then un-difference
"""

def fit_arima_110(series: np.ndarray):
    """Fit ARIMA(1,1,0) via OLS.  Returns (phi, const, last_val, last_diff)."""
    diff = np.diff(series)                    # d=1 differencing
    y = diff[1:]                              # response
    X = np.column_stack([np.ones(len(y)), diff[:-1]])  # intercept + lag-1
    # OLS: β = (XᵀX)⁻¹ Xᵀy
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    const, phi = beta[0], beta[1]
    return phi, const, series[-1], diff[-1]  # phi, c, last level, last diff

def forecast_arima_110(phi, const, last_level, last_diff, h: int):
    """Recursively forecast h steps."""
    levels = []
    level = last_level
    prev_diff = last_diff
    for _ in range(h):
        next_diff = const + phi * prev_diff
        level = level + next_diff
        levels.append(level)
        prev_diff = next_diff
    return np.array(levels)


# ═══════════════════════════════════════════════════════════════
# 1-B  PROPHET-STYLE MODEL  (Trend + Fourier Seasonality, numpy)
# ═══════════════════════════════════════════════════════════════
"""
Simplified Prophet logic:
  1. Fit a piecewise-linear TREND via OLS over t = 1…T
  2. Add a single Fourier pair (sin/cos, period = 12 months)
     to capture any annual seasonality signal
  3. OLS: y = a·t + b + A·sin(2πt/12) + B·cos(2πt/12)
  4. Forecast by extrapolating t → T+1, T+2, …
"""

def fit_prophet_style(series: np.ndarray):
    """Fit trend + annual Fourier seasonality via OLS."""
    n = len(series)
    t = np.arange(1, n + 1, dtype=float)
    period = 12.0
    s = np.sin(2 * np.pi * t / period)
    c = np.cos(2 * np.pi * t / period)
    X = np.column_stack([t, np.ones(n), s, c])   # [slope, intercept, sin, cos]
    beta = np.linalg.lstsq(X, series, rcond=None)[0]
    return beta, n

def forecast_prophet_style(beta, last_t: int, h: int):
    """Extrapolate the fitted model h steps beyond last_t."""
    period = 12.0
    forecasts = []
    for i in range(1, h + 1):
        t = last_t + i
        s = np.sin(2 * np.pi * t / period)
        c = np.cos(2 * np.pi * t / period)
        yhat = beta[0]*t + beta[1] + beta[2]*s + beta[3]*c
        forecasts.append(max(yhat, 0))   # clamp to non-negative
    return np.array(forecasts)


# ── Run both models for each skill ───────────────────────────
all_metrics = {}

fig_ts, axes_ts = plt.subplots(len(SKILLS_TO_FORECAST), 1,
                                figsize=(10, 4.5 * len(SKILLS_TO_FORECAST)))
fig_ts.suptitle("Time-Series Forecasting: ARIMA vs Prophet-Style",
                fontsize=14, fontweight='bold', y=1.0)

for idx, skill in enumerate(SKILLS_TO_FORECAST):
    series = df_trends[skill].values.astype(float)
    months = df_trends["month"]

    train = series[:TRAIN_N]
    test  = series[TRAIN_N:]

    # ── ARIMA(1,1,0) ─────────────────────────────────────────
    phi, const, last_lv, last_diff = fit_arima_110(train)
    arima_pred = forecast_arima_110(phi, const, last_lv, last_diff, TEST_N)

    arima_rmse = rmse(test, arima_pred)
    arima_mae  = mae(test, arima_pred)
    arima_mape = mape(test, arima_pred)

    # ── Prophet-Style ─────────────────────────────────────────
    beta, last_t = fit_prophet_style(train)
    prophet_pred = forecast_prophet_style(beta, last_t, TEST_N)

    proph_rmse = rmse(test, prophet_pred)
    proph_mae  = mae(test, prophet_pred)
    proph_mape = mape(test, prophet_pred)

    all_metrics[skill] = {
        "ARIMA": {
            "RMSE": round(float(arima_rmse), 2),
            "MAE":  round(float(arima_mae),  2),
            "MAPE": round(float(arima_mape), 2),
            "predictions": arima_pred.tolist(),
        },
        "Prophet": {
            "RMSE": round(float(proph_rmse), 2),
            "MAE":  round(float(proph_mae),  2),
            "MAPE": round(float(proph_mape), 2),
            "predictions": prophet_pred.tolist(),
        },
        "actual_test": test.tolist(),
    }

    print(f"\n  [{skill}]")
    print(f"    Training series  : {train.tolist()}")
    print(f"    Actual (test)    : {test.tolist()}")
    print(f"    ARIMA(1,1,0) pred: {np.round(arima_pred).astype(int).tolist()}")
    print(f"      RMSE={arima_rmse:.1f}  MAE={arima_mae:.1f}  MAPE={arima_mape:.1f}%")
    print(f"    Prophet-style pred: {np.round(prophet_pred).astype(int).tolist()}")
    print(f"      RMSE={proph_rmse:.1f}  MAE={proph_mae:.1f}  MAPE={proph_mape:.1f}%")

    # ── Plot ─────────────────────────────────────────────────
    ax = axes_ts[idx]
    test_months = months[TRAIN_N:].values
    all_months  = months.values

    ax.plot(months[:TRAIN_N], train, 'o-', color='steelblue',
            label='Training data', linewidth=2)
    ax.plot(months[TRAIN_N-1:TRAIN_N+1],
            [train[-1], test[0]], '--', color='grey', alpha=0.4)

    ax.plot(months[TRAIN_N:], test, 's-', color='green',
            label='Actual (test)', linewidth=2)
    ax.plot(months[TRAIN_N:], arima_pred, '^--', color='crimson',
            label=f'ARIMA(1,1,0)  MAPE={arima_mape:.1f}%', linewidth=1.5)
    ax.plot(months[TRAIN_N:], prophet_pred, 'D--', color='orange',
            label=f'Prophet-style  MAPE={proph_mape:.1f}%', linewidth=1.5)

    ax.axvline(x=months[TRAIN_N - 1], color='grey', linestyle=':', alpha=0.6)
    ax.text(months[TRAIN_N - 1], ax.get_ylim()[0],
            '  train | test', fontsize=8, color='grey', va='bottom')

    ax.set_title(f"{skill} – Monthly Job Demand Forecast", fontsize=11, fontweight='bold')
    ax.set_ylabel("# Job Postings")
    ax.legend(fontsize=8)
    ax.grid(axis='y', alpha=0.3)
    ax.tick_params(axis='x', rotation=30)

fig_ts.tight_layout()
fig_ts.savefig(f"{OUTPUT}/ts_forecasting_all_skills.png", dpi=150, bbox_inches='tight')
plt.close(fig_ts)
print(f"\n  ✓ Saved: ts_forecasting_all_skills.png")


# ── Summary table ────────────────────────────────────────────
print("\n" + "─" * 65)
print(f"  {'Skill':<14} {'Model':<14} {'RMSE':>7} {'MAE':>7} {'MAPE%':>7}")
print("─" * 65)
for skill in SKILLS_TO_FORECAST:
    for model in ["ARIMA", "Prophet"]:
        m = all_metrics[skill][model]
        print(f"  {skill:<14} {model:<14} {m['RMSE']:>7.1f} {m['MAE']:>7.1f} {m['MAPE']:>7.1f}%")
print("─" * 65)


# ═══════════════════════════════════════════════════════════════
# PART 2 — HOT SKILL CLASSIFICATION
# ═══════════════════════════════════════════════════════════════
print("\n" + "=" * 65)
print("  PART 2: HOT-SKILL CLASSIFICATION")
print("=" * 65)

# ── 2-A  Define Target: is_hot_role ──────────────────────────
"""
A job is labelled 'hot' (1) if it meets AT LEAST ONE of:
  • Salary above 75th percentile (salary_mid_inr)
  • premium_skill_count >= 2  (requires advanced/premium tech stack)
This captures high-demand, high-value postings.
"""

sal_p75   = df_jobs["salary_mid_inr"].quantile(0.75)
prem_thr  = 2

df_jobs["is_hot_role"] = (
    (df_jobs["salary_mid_inr"] >= sal_p75) |
    (df_jobs["premium_skill_count"] >= prem_thr)
).astype(int)

hot_pct = df_jobs["is_hot_role"].mean() * 100
print(f"\n  Target definition:")
print(f"    salary_mid_inr ≥ 75th pctile (≥ {sal_p75:,.0f} INR)")
print(f"    OR premium_skill_count ≥ {prem_thr}")
print(f"  Hot roles: {df_jobs['is_hot_role'].sum():,} / {len(df_jobs):,}  ({hot_pct:.1f}%)")
print(f"  Non-hot  : {(df_jobs['is_hot_role']==0).sum():,} ({100-hot_pct:.1f}%)")


# ── 2-B  Feature Engineering ──────────────────────────────────
skill_cols = [c for c in df_jobs.columns if c.startswith("skill_")]

# Encode categoricals
le_seniority = LabelEncoder()
le_work      = LabelEncoder()
le_emp       = LabelEncoder()

df_ml = df_jobs[skill_cols + [
    "seniority_level", "work_mode", "employment_type",
    "experience_min_yr", "experience_max_yr", "skills_count",
    "premium_skill_count", "is_hot_role"
]].copy().dropna(subset=["seniority_level", "work_mode"])

df_ml["seniority_enc"] = le_seniority.fit_transform(df_ml["seniority_level"].fillna("Unknown"))
df_ml["workmode_enc"]  = le_work.fit_transform(df_ml["work_mode"].fillna("Unknown"))
df_ml["emptype_enc"]   = le_emp.fit_transform(df_ml["employment_type"].fillna("Unknown"))
df_ml["exp_range"]     = (df_ml["experience_max_yr"] - df_ml["experience_min_yr"]).fillna(0)
df_ml["exp_mid"]       = ((df_ml["experience_min_yr"] + df_ml["experience_max_yr"]) / 2).fillna(0)

feature_cols = skill_cols + [
    "seniority_enc", "workmode_enc", "emptype_enc",
    "skills_count", "premium_skill_count",
    "exp_mid", "exp_range"
]

X = df_ml[feature_cols].fillna(0).values
y = df_ml["is_hot_role"].values

print(f"\n  Feature matrix  : {X.shape[0]:,} samples × {X.shape[1]} features")
print(f"  Skill features  : {len(skill_cols)}")
print(f"  Meta features   : seniority, work_mode, emp_type, skills_count,")
print(f"                    premium_skill_count, exp_mid, exp_range")


# ── 2-C  Train / Test Split ───────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

print(f"\n  Train set: {len(X_train):,}  |  Test set: {len(X_test):,}  (80/20 stratified split)")


# ── 2-D  Model Training ───────────────────────────────────────
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, C=1.0, random_state=42),
    "Random Forest":       RandomForestClassifier(n_estimators=100, max_depth=8,
                                                   random_state=42, n_jobs=-1),
    "Gradient Boosting":   GradientBoostingClassifier(n_estimators=100, learning_rate=0.1,
                                                       max_depth=4, random_state=42),
}

results = {}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

print("\n" + "─" * 65)
print(f"  {'Model':<25} {'CV Acc':>7} {'Acc':>7} {'Prec':>7} {'Rec':>7} {'F1':>7} {'AUC':>7}")
print("─" * 65)

for name, model in models.items():
    if name == "Logistic Regression":
        model.fit(X_train_sc, y_train)
        y_pred  = model.predict(X_test_sc)
        y_proba = model.predict_proba(X_test_sc)[:, 1]
        cv_score = cross_val_score(model, scaler.transform(X), y, cv=cv, scoring='accuracy').mean()
    else:
        model.fit(X_train, y_train)
        y_pred  = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        cv_score = cross_val_score(model, X, y, cv=cv, scoring='accuracy').mean()

    acc  = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec  = recall_score(y_test, y_pred)
    f1   = f1_score(y_test, y_pred)
    auc  = roc_auc_score(y_test, y_proba)

    results[name] = {
        "CV Accuracy": round(cv_score * 100, 2),
        "Accuracy":    round(acc * 100, 2),
        "Precision":   round(prec, 4),
        "Recall":      round(rec, 4),
        "F1":          round(f1, 4),
        "AUC-ROC":     round(auc, 4),
        "y_pred":      y_pred,
        "y_proba":     y_proba,
        "model":       model,
    }
    print(f"  {name:<25} {cv_score*100:>7.2f} {acc*100:>7.2f} {prec:>7.4f} {rec:>7.4f} {f1:>7.4f} {auc:>7.4f}")

print("─" * 65)


# ── 2-E  Feature Importance (Random Forest) ───────────────────
rf_model = results["Random Forest"]["model"]
feat_imp  = pd.Series(rf_model.feature_importances_, index=feature_cols)
top_feats = feat_imp.sort_values(ascending=False).head(15)

print("\n  Top 15 Feature Importances (Random Forest):")
for i, (feat, imp) in enumerate(top_feats.items(), 1):
    bar = "█" * int(imp * 200)
    print(f"    {i:2}. {feat:<30} {imp:.4f}  {bar}")


# ── 2-F  Best Model Classification Report ────────────────────
best_name = max(results, key=lambda k: results[k]["AUC-ROC"])
print(f"\n  Best Model by AUC-ROC: {best_name}")
print("\n  Classification Report:")
print(classification_report(y_test, results[best_name]["y_pred"],
                             target_names=["Not Hot", "Hot Role"]))


# ── 2-G  Plots ────────────────────────────────────────────────
# Confusion matrices
fig_cm, ax_cm = plt.subplots(1, 3, figsize=(15, 4))
fig_cm.suptitle("Confusion Matrices — Hot Skill Classification", fontsize=13, fontweight='bold')
for i, (name, res) in enumerate(results.items()):
    cm = confusion_matrix(y_test, res["y_pred"])
    disp = ConfusionMatrixDisplay(cm, display_labels=["Not Hot", "Hot Role"])
    disp.plot(ax=ax_cm[i], colorbar=False, cmap='Blues')
    ax_cm[i].set_title(name, fontsize=10, fontweight='bold')
    ax_cm[i].set_xlabel("Predicted")
    ax_cm[i].set_ylabel("Actual")
fig_cm.tight_layout()
fig_cm.savefig(f"{OUTPUT}/confusion_matrices.png", dpi=150, bbox_inches='tight')
plt.close(fig_cm)

# Feature importance bar chart
fig_fi, ax_fi = plt.subplots(figsize=(9, 6))
colors = ['#2196F3' if 'skill_' in f else '#FF9800' for f in top_feats.index]
top_feats.plot(kind='barh', ax=ax_fi, color=colors)
ax_fi.invert_yaxis()
ax_fi.set_title("Top 15 Feature Importances – Random Forest", fontsize=12, fontweight='bold')
ax_fi.set_xlabel("Importance Score")
ax_fi.grid(axis='x', alpha=0.3)
from matplotlib.patches import Patch
legend_els = [Patch(color='#2196F3', label='Skill feature'),
              Patch(color='#FF9800', label='Meta feature')]
ax_fi.legend(handles=legend_els, fontsize=9)
fig_fi.tight_layout()
fig_fi.savefig(f"{OUTPUT}/feature_importance.png", dpi=150, bbox_inches='tight')
plt.close(fig_fi)

# ROC curves
from sklearn.metrics import roc_curve
fig_roc, ax_roc = plt.subplots(figsize=(7, 6))
colors_roc = ['steelblue', 'darkorange', 'green']
for (name, res), col in zip(results.items(), colors_roc):
    fpr, tpr, _ = roc_curve(y_test, res["y_proba"])
    ax_roc.plot(fpr, tpr, label=f"{name}  AUC={res['AUC-ROC']:.3f}", color=col, linewidth=2)
ax_roc.plot([0,1],[0,1],'k--', linewidth=1, label='Random Classifier')
ax_roc.set_xlabel("False Positive Rate"); ax_roc.set_ylabel("True Positive Rate")
ax_roc.set_title("ROC Curves – Hot-Skill Classification", fontsize=12, fontweight='bold')
ax_roc.legend(fontsize=9); ax_roc.grid(alpha=0.3)
fig_roc.tight_layout()
fig_roc.savefig(f"{OUTPUT}/roc_curves.png", dpi=150, bbox_inches='tight')
plt.close(fig_roc)

print(f"\n  ✓ Saved: confusion_matrices.png")
print(f"  ✓ Saved: feature_importance.png")
print(f"  ✓ Saved: roc_curves.png")


# ═══════════════════════════════════════════════════════════════
# PART 3 — FORECAST EXTENSION: next 3 months
# ═══════════════════════════════════════════════════════════════
print("\n" + "=" * 65)
print("  PART 3: FORWARD FORECAST (May–Jul 2026)")
print("=" * 65)

future_months = pd.date_range(start='2026-05-01', periods=3, freq='MS')
forecast_rows = {"month": [m.strftime("%Y-%m") for m in future_months]}

for skill in SKILLS_TO_FORECAST:
    full_series = df_trends[skill].values.astype(float)
    phi_f, const_f, lv_f, diff_f = fit_arima_110(full_series)
    arima_future = forecast_arima_110(phi_f, const_f, lv_f, diff_f, 3)
    forecast_rows[f"{skill}_ARIMA"] = np.round(arima_future).astype(int).tolist()

    beta_f, last_t_f = fit_prophet_style(full_series)
    proph_future = forecast_prophet_style(beta_f, last_t_f, 3)
    forecast_rows[f"{skill}_Prophet"] = np.round(proph_future).astype(int).tolist()

df_forecast = pd.DataFrame(forecast_rows)
print(df_forecast.to_string(index=False))
df_forecast.to_csv(f"{OUTPUT}/future_forecast.csv", index=False)
print(f"\n  ✓ Saved: future_forecast.csv")


# ═══════════════════════════════════════════════════════════════
# SAVE ALL METRICS  
# ═══════════════════════════════════════════════════════════════
metrics_summary = {
    "forecasting": all_metrics,
    "classification": {
        name: {k: v for k, v in res.items()
               if k not in ["y_pred", "y_proba", "model"]}
        for name, res in results.items()
    }
}
with open(f"{OUTPUT}/all_metrics.json", "w") as f:
    json.dump(metrics_summary, f, indent=2)
print(f"\n  ✓ Saved: all_metrics.json")

print("\n" + "=" * 65)
print("  ALL ANALYSIS COMPLETE")
print("=" * 65)
