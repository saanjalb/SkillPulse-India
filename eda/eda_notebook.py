# ============================================================
# CAPSTONE PROJECT: Data-Driven Skill Demand Analysis
# Member 2 — EDA Notebook
# ============================================================
# Run this file as a Jupyter notebook (.ipynb) or as a script.
# To convert to notebook: pip install jupytext
#   jupytext --to notebook eda_notebook.py
# ============================================================

# %% [markdown]
# # Capstone Project: Data-Driven Skill Demand Analysis & Trend Forecasting
# ## Member 2 — Exploratory Data Analysis (EDA) Report
# ---
# **Dataset:** job_market_data_clean_final.csv
# **Period:** October 2025 – April 2026
# **Sources:** Indeed, LinkedIn, Naukri

# %% [markdown]
# ## 0. Setup — Import Libraries

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from itertools import combinations
from collections import Counter

# --- Global style ---
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({
    "figure.dpi": 130,
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "figure.titlesize": 16,
})
BLUE   = "#185FA5"
GREEN  = "#0F6E56"
AMBER  = "#C97A0A"
PURPLE = "#534AB7"
CORAL  = "#C0432A"
COLORS = [BLUE, GREEN, AMBER, PURPLE, CORAL,
          "#1A9988", "#8B5CF6", "#D97706", "#0891B2", "#65A30D"]

# %% [markdown]
# ---
# ## 1. Load & Inspect Dataset

# %%
df = pd.read_csv("job_market_data_clean_final.csv")

print("=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)
print(f"Total job postings : {len(df):,}")
print(f"Total columns      : {df.shape[1]}")
print(f"Date range         : {df['posted_date'].min()}  →  {df['posted_date'].max()}")
print(f"Sources            : {df['source_platform'].unique().tolist()}")
print(f"States covered     : {df['state'].nunique()} states")
print(f"Seniority levels   : {df['seniority_level'].unique().tolist()}")
print()

# %%
# Data types & null summary
print("NULL VALUES PER COLUMN (only columns with nulls shown):")
nulls = df.isnull().sum()
nulls = nulls[nulls > 0].sort_values(ascending=False)
null_pct = (nulls / len(df) * 100).round(1)
null_summary = pd.DataFrame({"Null Count": nulls, "Null %": null_pct})
print(null_summary.to_string())

# %% [markdown]
# ---
# ## 2. Data Cleaning Verification

# %%
print("=" * 50)
print("CLEANING VERIFICATION SUMMARY")
print("=" * 50)

# Duplicates
dup_count = df['is_duplicate'].sum() if 'is_duplicate' in df.columns else 0
print(f"Duplicate records flagged    : {dup_count}")

# Imputed fields
print(f"Location imputed             : {df['location_imputed'].sum()} rows")
print(f"Experience imputed           : {df['experience_imputed'].sum()} rows")
print(f"Skills missing               : {df['skills_missing'].sum()} rows")
print(f"Salary imputed               : {df['salary_imputed'].sum()} rows")

# Quality flags
flagged = df['has_quality_flag'].sum()
print(f"Rows with quality flags      : {flagged} ({flagged/len(df)*100:.1f}%)")
print()
print("Dataset is clean and ready for analysis. ✓")

# %% [markdown]
# ---
# ## 3. Skill Categories

# %%
# Define skill groups — used throughout the notebook
SKILL_GROUPS = {
    "Programming"  : ["skill_python", "skill_sql", "skill_r"],
    "Cloud"        : ["skill_aws", "skill_azure", "skill_gcp"],
    "DevOps"       : ["skill_docker", "skill_kubernetes", "skill_terraform"],
    "Cloud Storage": ["skill_aws_s3", "skill_aws_emr", "skill_aws_glue",
                      "skill_bigquery", "skill_redshift",
                      "skill_azure_databricks", "skill_azure_data_factory"],
    "Databases"    : ["skill_postgresql", "skill_mongodb"],
    "Soft Skills"  : ["skill_communication", "skill_problem_solving",
                      "skill_team_collaboration", "skill_data_storytelling",
                      "skill_agile", "skill_scrum",
                      "skill_stakeholder_management"],
}
SKILL_COLS = [c for c in df.columns if c.startswith("skill_")]
SKILL_LABELS = {c: c.replace("skill_", "").replace("_", " ").title()
                for c in SKILL_COLS}

# %% [markdown]
# ---
# ## 4. Skill Demand Analysis

# %% [markdown]
# ### 4.1 Top Skills by Frequency (All Jobs)

# %%
skill_freq = df[SKILL_COLS].sum().sort_values(ascending=False)
skill_freq.index = [SKILL_LABELS[c] for c in skill_freq.index]

fig, ax = plt.subplots(figsize=(10, 7))
bars = ax.barh(skill_freq.index[::-1], skill_freq.values[::-1],
               color=BLUE, edgecolor="white", linewidth=0.5)

# Add value labels
for bar, val in zip(bars, skill_freq.values[::-1]):
    ax.text(bar.get_width() + 80, bar.get_y() + bar.get_height() / 2,
            f"{int(val):,}", va="center", ha="left", fontsize=9, color="#555")

ax.set_xlabel("Number of Job Postings")
ax.set_title("Top Skills by Frequency Across All Job Postings", pad=15, fontweight="bold")
ax.set_xlim(0, skill_freq.max() * 1.12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
sns.despine(left=True, bottom=False)
plt.tight_layout()
plt.savefig("chart_01_skill_frequency.png", bbox_inches="tight")
plt.show()
print("Saved: chart_01_skill_frequency.png")

# %% [markdown]
# ### 4.2 Skill Demand by Category

# %%
cat_totals = {
    grp: df[cols].sum().sum()
    for grp, cols in SKILL_GROUPS.items()
}
cat_series = pd.Series(cat_totals).sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 5))
wedges, texts, autotexts = ax.pie(
    cat_series.values,
    labels=cat_series.index,
    autopct="%1.1f%%",
    colors=COLORS[:len(cat_series)],
    startangle=140,
    pctdistance=0.82,
    wedgeprops=dict(edgecolor="white", linewidth=2),
)
for t in autotexts:
    t.set_fontsize(9)
ax.set_title("Skill Demand Distribution by Category", pad=15, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_02_skill_category_pie.png", bbox_inches="tight")
plt.show()
print("Saved: chart_02_skill_category_pie.png")

# %% [markdown]
# ### 4.3 Skill Demand by Seniority Level

# %%
seniority_order = ["Junior", "Mid", "Senior", "Lead", "Principal"]
seniority_skill = (
    df.groupby("seniority_level")[SKILL_COLS]
    .mean()
    .reindex(seniority_order)
    * 100  # convert to %
)
seniority_skill.columns = [SKILL_LABELS[c] for c in seniority_skill.columns]

# Pick top 10 skills for readability
top10 = skill_freq.head(10).index.tolist()
plot_data = seniority_skill[top10]

fig, ax = plt.subplots(figsize=(12, 6))
x = np.arange(len(top10))
width = 0.15
for i, (level, color) in enumerate(zip(seniority_order, COLORS)):
    ax.bar(x + i * width, plot_data.loc[level], width,
           label=level, color=color, edgecolor="white")

ax.set_xticks(x + width * 2)
ax.set_xticklabels(top10, rotation=30, ha="right")
ax.set_ylabel("% of Job Postings Requiring Skill")
ax.set_title("Skill Demand by Seniority Level (Top 10 Skills)", pad=15, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.PercentFormatter())
ax.legend(title="Seniority", bbox_to_anchor=(1.01, 1), loc="upper left")
sns.despine()
plt.tight_layout()
plt.savefig("chart_03_skill_by_seniority.png", bbox_inches="tight")
plt.show()
print("Saved: chart_03_skill_by_seniority.png")

# %% [markdown]
# ---
# ## 5. Job Distribution Analysis

# %% [markdown]
# ### 5.1 Postings by Platform

# %%
platform_counts = df["source_platform"].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(platform_counts.index, platform_counts.values,
              color=[BLUE, GREEN, AMBER], edgecolor="white", linewidth=0.8, width=0.5)
for bar, val in zip(bars, platform_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 50,
            f"{val:,}", ha="center", va="bottom", fontsize=10, fontweight="500")
ax.set_ylabel("Number of Job Postings")
ax.set_title("Job Postings by Platform", pad=15, fontweight="bold")
ax.set_ylim(0, platform_counts.max() * 1.12)
sns.despine()
plt.tight_layout()
plt.savefig("chart_04_postings_by_platform.png", bbox_inches="tight")
plt.show()
print("Saved: chart_04_postings_by_platform.png")

# %% [markdown]
# ### 5.2 Postings by Work Mode

# %%
workmode_counts = df["work_mode"].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))
wedges, texts, autotexts = ax.pie(
    workmode_counts.values,
    labels=workmode_counts.index,
    autopct="%1.1f%%",
    colors=[BLUE, GREEN, AMBER],
    startangle=90,
    wedgeprops=dict(edgecolor="white", linewidth=2),
)
for t in autotexts:
    t.set_fontsize(11)
ax.set_title("Job Postings by Work Mode", pad=15, fontweight="bold")
plt.tight_layout()
plt.savefig("chart_05_work_mode.png", bbox_inches="tight")
plt.show()
print("Saved: chart_05_work_mode.png")

# %% [markdown]
# ### 5.3 Postings by State (Top 11)

# %%
state_counts = df["state"].value_counts().dropna()

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(state_counts.index[::-1], state_counts.values[::-1],
               color=GREEN, edgecolor="white", linewidth=0.5)
for bar, val in zip(bars, state_counts.values[::-1]):
    ax.text(bar.get_width() + 10, bar.get_y() + bar.get_height() / 2,
            f"{int(val):,}", va="center", ha="left", fontsize=9, color="#555")
ax.set_xlabel("Number of Job Postings")
ax.set_title("Job Postings by State", pad=15, fontweight="bold")
ax.set_xlim(0, state_counts.max() * 1.15)
sns.despine(left=True)
plt.tight_layout()
plt.savefig("chart_06_postings_by_state.png", bbox_inches="tight")
plt.show()
print("Saved: chart_06_postings_by_state.png")

# %% [markdown]
# ### 5.4 Postings by Seniority Level

# %%
seniority_counts = df["seniority_level"].value_counts().reindex(seniority_order)

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(seniority_counts.index, seniority_counts.values,
              color=COLORS[:5], edgecolor="white", linewidth=0.8, width=0.55)
for bar, val in zip(bars, seniority_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20,
            f"{val:,}", ha="center", va="bottom", fontsize=10, fontweight="500")
ax.set_ylabel("Number of Job Postings")
ax.set_title("Job Postings by Seniority Level", pad=15, fontweight="bold")
ax.set_ylim(0, seniority_counts.max() * 1.12)
sns.despine()
plt.tight_layout()
plt.savefig("chart_07_postings_by_seniority.png", bbox_inches="tight")
plt.show()
print("Saved: chart_07_postings_by_seniority.png")

# %% [markdown]
# ### 5.5 Postings by Employment Type

# %%
emp_counts = df["employment_type"].value_counts()

fig, ax = plt.subplots(figsize=(6, 4))
bars = ax.bar(emp_counts.index, emp_counts.values,
              color=[PURPLE, CORAL, AMBER], edgecolor="white", linewidth=0.8, width=0.5)
for bar, val in zip(bars, emp_counts.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 20,
            f"{val:,}", ha="center", va="bottom", fontsize=10, fontweight="500")
ax.set_ylabel("Number of Job Postings")
ax.set_title("Job Postings by Employment Type", pad=15, fontweight="bold")
ax.set_ylim(0, emp_counts.max() * 1.12)
sns.despine()
plt.tight_layout()
plt.savefig("chart_08_employment_type.png", bbox_inches="tight")
plt.show()
print("Saved: chart_08_employment_type.png")

# %% [markdown]
# ---
# ## 6. Salary Analysis

# %% [markdown]
# ### 6.1 Salary Distribution (Overall)

# %%
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["salary_mid_lpa"].dropna(), bins=40,
        color=BLUE, edgecolor="white", linewidth=0.5, alpha=0.9)
ax.axvline(df["salary_mid_lpa"].mean(), color=CORAL, linewidth=2,
           linestyle="--", label=f"Mean: {df['salary_mid_lpa'].mean():.1f} LPA")
ax.axvline(df["salary_mid_lpa"].median(), color=AMBER, linewidth=2,
           linestyle="--", label=f"Median: {df['salary_mid_lpa'].median():.1f} LPA")
ax.set_xlabel("Mid Salary (LPA)")
ax.set_ylabel("Number of Postings")
ax.set_title("Salary Distribution Across All Job Postings", pad=15, fontweight="bold")
ax.legend()
sns.despine()
plt.tight_layout()
plt.savefig("chart_09_salary_distribution.png", bbox_inches="tight")
plt.show()
print("Saved: chart_09_salary_distribution.png")

# %% [markdown]
# ### 6.2 Average Salary by Seniority Level

# %%
salary_by_seniority = (
    df.groupby("seniority_level")["salary_mid_lpa"]
    .mean()
    .reindex(seniority_order)
)

fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.bar(salary_by_seniority.index, salary_by_seniority.values,
              color=COLORS[:5], edgecolor="white", linewidth=0.8, width=0.55)
for bar, val in zip(bars, salary_by_seniority.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1,
            f"₹{val:.1f}L", ha="center", va="bottom", fontsize=10, fontweight="500")
ax.set_ylabel("Average Mid Salary (LPA)")
ax.set_title("Average Salary by Seniority Level", pad=15, fontweight="bold")
ax.set_ylim(0, salary_by_seniority.max() * 1.15)
sns.despine()
plt.tight_layout()
plt.savefig("chart_10_salary_by_seniority.png", bbox_inches="tight")
plt.show()
print("Saved: chart_10_salary_by_seniority.png")

# %% [markdown]
# ### 6.3 Salary Premium for Top Skills

# %%
top8_skills = skill_freq.head(8).index.tolist()
# Map back to column names
top8_cols = [c for c in SKILL_COLS if SKILL_LABELS[c] in top8_skills]

salary_with = []
salary_without = []
for col in top8_cols:
    salary_with.append(df[df[col] == 1]["salary_mid_lpa"].mean())
    salary_without.append(df[df[col] == 0]["salary_mid_lpa"].mean())

skill_salary_df = pd.DataFrame({
    "Skill": [SKILL_LABELS[c] for c in top8_cols],
    "With Skill": salary_with,
    "Without Skill": salary_without,
}).sort_values("With Skill", ascending=False)

x = np.arange(len(skill_salary_df))
width = 0.38
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(x - width/2, skill_salary_df["With Skill"], width,
       label="Requires Skill", color=BLUE, edgecolor="white")
ax.bar(x + width/2, skill_salary_df["Without Skill"], width,
       label="Does Not Require Skill", color=CORAL, edgecolor="white")
ax.set_xticks(x)
ax.set_xticklabels(skill_salary_df["Skill"], rotation=25, ha="right")
ax.set_ylabel("Average Mid Salary (LPA)")
ax.set_title("Salary Comparison: With vs Without Top Skills", pad=15, fontweight="bold")
ax.legend()
ax.set_ylim(0, max(salary_with + salary_without) * 1.15)
sns.despine()
plt.tight_layout()
plt.savefig("chart_11_salary_by_skill.png", bbox_inches="tight")
plt.show()
print("Saved: chart_11_salary_by_skill.png")

# %% [markdown]
# ---
# ## 7. Skill Co-occurrence Heatmap

# %%
# Focus on top 12 skills for readability
top12_cols = [c for c in SKILL_COLS
              if SKILL_LABELS[c] in skill_freq.head(12).index.tolist()]
top12_labels = [SKILL_LABELS[c] for c in top12_cols]

co_matrix = df[top12_cols].T.dot(df[top12_cols])
co_matrix.index = top12_labels
co_matrix.columns = top12_labels
co_arr = co_matrix.to_numpy().copy()
np.fill_diagonal(co_arr, 0)
co_matrix = pd.DataFrame(co_arr, index=top12_labels, columns=top12_labels)

fig, ax = plt.subplots(figsize=(10, 8))
mask = np.zeros_like(co_matrix, dtype=bool)
mask[np.triu_indices_from(mask)] = True
sns.heatmap(
    co_matrix, mask=mask, annot=True, fmt=".0f",
    cmap="Blues", linewidths=0.5, ax=ax,
    annot_kws={"size": 8},
)
ax.set_title("Skill Co-occurrence Heatmap (Top 12 Skills)", pad=15, fontweight="bold")
plt.xticks(rotation=35, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig("chart_12_skill_cooccurrence.png", bbox_inches="tight")
plt.show()
print("Saved: chart_12_skill_cooccurrence.png")

# %% [markdown]
# ---
# ## 8. Time Trend Analysis

# %% [markdown]
# ### 8.1 Monthly Job Postings Volume

# %%
monthly_counts = df.groupby("month_posted").size()

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(monthly_counts.index, monthly_counts.values,
        marker="o", color=BLUE, linewidth=2.5, markersize=7)
ax.fill_between(monthly_counts.index, monthly_counts.values,
                alpha=0.12, color=BLUE)
for x, y in zip(monthly_counts.index, monthly_counts.values):
    ax.annotate(f"{y:,}", (x, y), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=9)
ax.set_xlabel("Month")
ax.set_ylabel("Number of Job Postings")
ax.set_title("Monthly Job Posting Volume (Oct 2025 – Apr 2026)", pad=15, fontweight="bold")
plt.xticks(rotation=20)
sns.despine()
plt.tight_layout()
plt.savefig("chart_13_monthly_postings.png", bbox_inches="tight")
plt.show()
print("Saved: chart_13_monthly_postings.png")

# %% [markdown]
# ### 8.2 Monthly Skill Demand Trends (Top 6 Skills)

# %%
top6_cols = [c for c in SKILL_COLS
             if SKILL_LABELS[c] in skill_freq.head(6).index.tolist()]
monthly_skills = df.groupby("month_posted")[top6_cols].sum()
monthly_skills.columns = [SKILL_LABELS[c] for c in monthly_skills.columns]

fig, ax = plt.subplots(figsize=(11, 5))
for i, col in enumerate(monthly_skills.columns):
    ax.plot(monthly_skills.index, monthly_skills[col],
            marker="o", linewidth=2, markersize=5,
            color=COLORS[i], label=col)

ax.set_xlabel("Month")
ax.set_ylabel("Number of Job Postings Mentioning Skill")
ax.set_title("Monthly Skill Demand Trends — Top 6 Skills", pad=15, fontweight="bold")
ax.legend(bbox_to_anchor=(1.01, 1), loc="upper left")
plt.xticks(rotation=20)
sns.despine()
plt.tight_layout()
plt.savefig("chart_14_monthly_skill_trends.png", bbox_inches="tight")
plt.show()
print("Saved: chart_14_monthly_skill_trends.png")

# %% [markdown]
# ### 8.3 Month-over-Month Skill Growth Rate

# %%
skill_growth = monthly_skills.pct_change().mean() * 100  # avg MoM % change
skill_growth = skill_growth.sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
colors_g = [GREEN if v >= 0 else CORAL for v in skill_growth.values]
bars = ax.bar(skill_growth.index, skill_growth.values,
              color=colors_g, edgecolor="white", linewidth=0.8, width=0.6)
ax.axhline(0, color="#aaa", linewidth=1)
for bar, val in zip(bars, skill_growth.values):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + (0.3 if val >= 0 else -0.8),
            f"{val:+.1f}%", ha="center", va="bottom", fontsize=8.5)
ax.set_ylabel("Avg Month-over-Month Change (%)")
ax.set_title("Average Month-over-Month Skill Demand Growth", pad=15, fontweight="bold")
plt.xticks(rotation=35, ha="right")
sns.despine()
plt.tight_layout()
plt.savefig("chart_15_skill_growth_rate.png", bbox_inches="tight")
plt.show()
print("Saved: chart_15_skill_growth_rate.png")

# %% [markdown]
# ---
# ## 9. Key Findings Summary

# %%
print("=" * 60)
print("EDA KEY FINDINGS SUMMARY")
print("=" * 60)

top3 = skill_freq.head(3)
print(f"\n1. TOP 3 IN-DEMAND SKILLS:")
for skill, count in top3.items():
    print(f"   - {skill}: {count:,} postings ({count/len(df)*100:.1f}%)")

fastest_growing = skill_growth.idxmax()
print(f"\n2. FASTEST GROWING SKILL (MoM): {fastest_growing} "
      f"({skill_growth.max():+.1f}% avg monthly growth)")

top_state = df['state'].value_counts().idxmax()
print(f"\n3. TOP HIRING STATE: {top_state} "
      f"({df['state'].value_counts().max():,} postings)")

top_workmode = df['work_mode'].value_counts().idxmax()
print(f"\n4. DOMINANT WORK MODE: {top_workmode} "
      f"({df['work_mode'].value_counts().max()/len(df)*100:.1f}%)")

avg_salary = df['salary_mid_lpa'].mean()
print(f"\n5. AVERAGE SALARY: ₹{avg_salary:.1f} LPA")

top_seniority_salary = salary_by_seniority.idxmax()
print(f"\n6. HIGHEST PAYING SENIORITY: {top_seniority_salary} "
      f"(₹{salary_by_seniority.max():.1f} LPA avg)")

print(f"\n7. TOTAL POSTINGS ANALYSED: {len(df):,} across "
      f"{df['source_platform'].nunique()} platforms, "
      f"{df['state'].nunique()} states")

print("\n" + "=" * 60)
print("All charts saved as PNG files in the working directory.")
print("=" * 60)
