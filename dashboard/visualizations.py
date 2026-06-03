"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
MEMBER 4 — Visualisation Designer & Dashboard Developer
Project: Data-Driven Skill Demand Analysis & Trend Forecasting
Cummins College of Engineering for Women, Pune — IT Capstone
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Deliverables:
  1. Frequency plots   → outputs/chart_01_skill_frequency.html
  2. Heatmaps          → outputs/chart_02_skill_heatmap.html
                         outputs/chart_03_salary_heatmap.html
  3. Geo map           → outputs/chart_04_geo_map.html
  4. Co-occurrence     → outputs/chart_05_cooccurrence.html
  5. Trend lines       → outputs/chart_06_monthly_trend.html
  6. Skill by role     → outputs/chart_07_skill_by_seniority.html
  7. Distribution      → outputs/chart_08_salary_distribution.html
  8. Donut charts      → outputs/chart_09_work_mode.html
  9. Job title cloud   → outputs/chart_10_job_titles.html
 10. Full dashboard    → outputs/member4_dashboard.html  ← MAIN

Run:
    pip install plotly pandas numpy scipy kaleido seaborn
    python member4_visualizations.py
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from pathlib import Path
import warnings
import os


warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────
DATA_PATH = Path("job_market_data_clean_final.csv")
OUTPUT_DIR = Path("../outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ── Palette ──────────────────────────────────
BG      = "#050a0f"
CARD    = "#0c1520"
BORDER  = "#1a2a3a"
CYAN    = "#00d4ff"
AMBER   = "#ffb800"
GREEN   = "#00ff9d"
PURPLE  = "#b48eff"
CORAL   = "#ff6b6b"
TEAL    = "#00b4d8"
TEXT    = "#e2e8f0"
MUTED   = "#64748b"
GRID    = "#0f2030"

PALETTE = [CYAN, AMBER, GREEN, PURPLE, CORAL, TEAL,
           "#ff9f43", "#54a0ff", "#5f27cd", "#ee5a24",
           "#0be881", "#f368e0"]

LAYOUT_BASE = dict(
    paper_bgcolor=BG,
    plot_bgcolor=CARD,
    font=dict(family="'JetBrains Mono', 'Fira Code', monospace", color=TEXT, size=12),
    title_font=dict(size=17, color=CYAN, family="'Oxanium', 'DM Sans', sans-serif"),
    margin=dict(l=60, r=40, t=70, b=60),
    legend=dict(bgcolor=CARD, bordercolor=BORDER, borderwidth=1, font=dict(color=TEXT)),
)

# ─────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────

SKILL_COLS = [
    "skill_python","skill_docker","skill_sql","skill_kubernetes","skill_terraform",
    "skill_r","skill_aws","skill_aws_emr","skill_azure","skill_redshift",
    "skill_aws_glue","skill_bigquery","skill_azure_databricks","skill_aws_s3",
    "skill_azure_data_factory","skill_agile","skill_stakeholder_management",
    "skill_scrum","skill_gcp","skill_problem_solving","skill_communication",
    "skill_team_collaboration","skill_data_storytelling","skill_postgresql","skill_mongodb",
]

SKILL_LABELS = {c: c.replace("skill_","").replace("_"," ").title() for c in SKILL_COLS}
SKILL_CATEGORIES = {
    "Core Lang":   ["skill_python","skill_r","skill_sql"],
    "Containers":  ["skill_docker","skill_kubernetes","skill_terraform"],
    "AWS Cloud":   ["skill_aws","skill_aws_emr","skill_aws_glue","skill_aws_s3","skill_redshift"],
    "Azure Cloud": ["skill_azure","skill_azure_databricks","skill_azure_data_factory"],
    "Multi-Cloud": ["skill_bigquery","skill_gcp"],
    "Databases":   ["skill_postgresql","skill_mongodb"],
    "Process":     ["skill_agile","skill_scrum"],
    "Soft Skills": ["skill_stakeholder_management","skill_communication",
                    "skill_team_collaboration","skill_problem_solving","skill_data_storytelling"],
}


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, low_memory=False)
    df["posted_date"] = pd.to_datetime(df["posted_date"], errors="coerce")
    df["city_clean"]  = df["city"].str.replace(r"\s*/\s*Remote", "", regex=True).str.strip()
    for c in SKILL_COLS:
        if c in df.columns:
            df[c] = df[c].fillna(0).astype(int).clip(0, 1)
    print(f"[LOAD] {len(df):,} rows × {df.shape[1]} columns")
    return df


# ─────────────────────────────────────────────
# CHART 01 — SKILL FREQUENCY (horizontal bar)
# ─────────────────────────────────────────────

def chart_skill_frequency(df: pd.DataFrame) -> go.Figure:
    """Horizontal bar — full 25-skill demand ranking."""
    cols   = [c for c in SKILL_COLS if c in df.columns]
    counts = df[cols].sum().sort_values()
    labels = [SKILL_LABELS.get(c, c) for c in counts.index]

    # Colour by category
    cat_map = {}
    for cat, skills in SKILL_CATEGORIES.items():
        for s in skills:
            cat_map[s] = cat
    cat_colors = {
        "Core Lang":"#00d4ff","Containers":"#ffb800","AWS Cloud":"#ff9f43",
        "Azure Cloud":"#54a0ff","Multi-Cloud":"#00ff9d","Databases":"#f368e0",
        "Process":"#b48eff","Soft Skills":"#ff6b6b",
    }
    bar_colors = [cat_colors.get(cat_map.get(c,""), CYAN) for c in counts.index]

    fig = go.Figure(go.Bar(
        x=counts.values, y=labels, orientation="h",
        marker_color=bar_colors,
        marker_line_width=0,
        text=[f"  {v:,}" for v in counts.values],
        textposition="outside",
        textfont=dict(color=TEXT, size=11),
        hovertemplate="<b>%{y}</b><br>Demand: %{x:,} postings<extra></extra>",
    ))
    # Category legend annotations
    for cat, color in cat_colors.items():
        fig.add_annotation(x=0, y=0, text="", showarrow=False)

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Skill Demand Frequency — All 25 Tracked Skills",
        xaxis=dict(title="Job Postings", gridcolor=GRID, color=TEXT, showgrid=True),
        yaxis=dict(color=TEXT, tickfont=dict(size=11)),
        height=750,
    )
    return fig


# ─────────────────────────────────────────────
# CHART 02 — SKILL CO-OCCURRENCE HEATMAP
# ─────────────────────────────────────────────

def chart_skill_heatmap(df: pd.DataFrame) -> go.Figure:
    """Pearson correlation heatmap across all 25 skills."""
    cols   = [c for c in SKILL_COLS if c in df.columns]
    corr   = df[cols].astype(int).corr().round(3)
    labels = [SKILL_LABELS.get(c, c) for c in cols]

    # Custom diverging colorscale: navy → card → cyan
    colorscale = [
        [0.0,  "#0d2137"],
        [0.35, CARD],
        [0.5,  "#1a3a5c"],
        [0.75, "#0099cc"],
        [1.0,  CYAN],
    ]

    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=labels, y=labels,
        colorscale=colorscale,
        zmid=0,
        text=[[f"{v:.2f}" for v in row] for row in corr.values],
        texttemplate="%{text}",
        textfont=dict(size=8, color=TEXT),
        hovertemplate="<b>%{x}</b> ↔ <b>%{y}</b><br>Pearson r = %{z:.3f}<extra></extra>",
        colorbar=dict(title=dict(text="Pearson r", font=dict(color=TEXT)),
        tickfont=dict(color=TEXT)
        ),
    ))
    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Skill Co-occurrence Correlation Matrix (Pearson r)",
        xaxis=dict(tickangle=-45, color=TEXT, tickfont=dict(size=9)),
        yaxis=dict(color=TEXT, tickfont=dict(size=9), autorange="reversed"),
        height=780,
    )
    return fig


# ─────────────────────────────────────────────
# CHART 03 — SALARY HEATMAP by Seniority × Skill Category
# ─────────────────────────────────────────────

def chart_salary_heatmap(df: pd.DataFrame) -> go.Figure:
    """Average salary LPA for each seniority × skill category combination."""
    levels = ["Junior", "Mid", "Senior", "Lead", "Principal"]
    cats   = list(SKILL_CATEGORIES.keys())
    matrix = []

    for cat in cats:
        row = []
        cat_skills = [s for s in SKILL_CATEGORIES[cat] if s in df.columns]
        for lvl in levels:
            sub = df[(df["seniority_level"] == lvl) & (df[cat_skills].sum(axis=1) > 0)]
            mean_sal = sub["salary_mid_lpa"].mean() if len(sub) > 0 else np.nan
            row.append(round(mean_sal, 2) if not np.isnan(mean_sal) else 0)
        matrix.append(row)

    fig = go.Figure(go.Heatmap(
        z=matrix,
        x=levels, y=cats,
        colorscale=[[0, "#0c1520"], [0.5, "#0077aa"], [1.0, AMBER]],
        text=[[f"{v:.1f} LPA" for v in row] for row in matrix],
        texttemplate="%{text}",
        textfont=dict(size=11, color=TEXT),
        hovertemplate="<b>%{y}</b> × <b>%{x}</b><br>Avg Salary: %{z:.2f} LPA<extra></extra>",
        colorbar=dict(
            title=dict(text="Avg LPA", font=dict(color=TEXT)),
            tickfont=dict(color=TEXT)
        ),
    ))

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Avg Salary (LPA) — Seniority × Skill Category",
        xaxis=dict(color=TEXT, title="Seniority Level"),
        yaxis=dict(color=TEXT, title="Skill Category"),
    )

    return fig


# ─────────────────────────────────────────────
# CHART 04 — GEOGRAPHIC SCATTER (India cities)
# ─────────────────────────────────────────────

CITY_COORDS = {
    "Bengaluru":  (12.9716, 77.5946), "Mumbai":     (19.076, 72.8777),
    "Hyderabad":  (17.385, 78.4867),  "Pune":       (18.5204, 73.8567),
    "Delhi":      (28.7041, 77.1025), "Chennai":    (13.0827, 80.2707),
    "Kolkata":    (22.5726, 88.3639), "Ahmedabad":  (23.0225, 72.5714),
    "Kochi":      (9.9312, 76.2673),  "Jaipur":     (26.9124, 75.7873),
    "Noida":      (28.5355, 77.391),  "Gurugram":   (28.4595, 77.0266),
    "Chandigarh": (30.7333, 76.7794), "Lucknow":    (26.8467, 80.9462),
    "Bhopal":     (23.2599, 77.4126), "Coimbatore": (11.0168, 76.9558),
    "Nagpur":     (21.1458, 79.0882), "Indore":     (22.7196, 75.8577),
    "Visakhapatnam": (17.6868, 83.2185),
}

def chart_geo_map(df: pd.DataFrame) -> go.Figure:
    """Scattergeo India — bubble size = job count per city."""
    city_col = "city_clean"
    counts   = df[city_col].value_counts()
    rows     = []
    for city, cnt in counts.items():
        clean = city.split("(")[0].strip()
        coords = CITY_COORDS.get(clean)
        if coords:
            rows.append({"city": clean, "count": cnt,
                         "lat": coords[0], "lon": coords[1]})

    gdf = pd.DataFrame(rows).groupby("city").agg({"count":"sum","lat":"first","lon":"first"}).reset_index()
    gdf = gdf.sort_values("count", ascending=False)

    fig = go.Figure()

    # India outline (approximate polygon)
    fig.add_trace(go.Scattergeo(
        lat=gdf["lat"], lon=gdf["lon"],
        text=gdf["city"],
        customdata=gdf["count"],
        mode="markers+text",
        textposition="top center",
        textfont=dict(size=10, color=TEXT),
        marker=dict(
            size=gdf["count"] / gdf["count"].max() * 55 + 8,
            color=gdf["count"],
            colorscale=[[0, "#0c2a4a"], [0.5, "#0099cc"], [1.0, AMBER]],
            showscale=True,
            colorbar=dict(
                title=dict(text="Jobs", font=dict(color=TEXT)),
                tickfont=dict(color=TEXT),
                bgcolor=CARD, bordercolor=BORDER,
            ),
            line=dict(color=BG, width=1.5),
            opacity=0.9,
        ),
        hovertemplate="<b>%{text}</b><br>Job Postings: %{customdata:,}<extra></extra>",
        name="",
    ))

    fig.update_geos(
        scope="asia",
        center=dict(lat=22, lon=82),
        projection_scale=4.5,
        bgcolor=BG,
        showland=True,    landcolor="#0a1f30",
        showocean=True,   oceancolor=BG,
        showcountries=True, countrycolor=BORDER,
        showlakes=False,
        showcoastlines=True, coastlinecolor=BORDER,
        showframe=False,
    )
    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Geographic Distribution of Job Postings — India",
        height=600,
    )
    return fig


# ─────────────────────────────────────────────
# CHART 05 — CO-OCCURRENCE NETWORK-STYLE BARS
# ─────────────────────────────────────────────

def chart_cooccurrence_bars(df: pd.DataFrame) -> go.Figure:
    """For each top skill, show which other skills most co-occur with it."""
    top5 = df[[c for c in SKILL_COLS if c in df.columns]].sum().nlargest(5).index.tolist()

    fig = make_subplots(
        rows=1, cols=len(top5),
        subplot_titles=[SKILL_LABELS.get(s, s) for s in top5],
    )
    for i, target in enumerate(top5):
        subset = df[df[target] == 1]
        others = [c for c in SKILL_COLS if c != target and c in df.columns]
        co     = subset[others].sum().sort_values(ascending=True).tail(8)
        labels = [SKILL_LABELS.get(c, c) for c in co.index]

        fig.add_trace(go.Bar(
            x=co.values, y=labels, orientation="h",
            marker_color=PALETTE[i],
            hovertemplate=f"<b>{SKILL_LABELS.get(target,target)}</b> + <b>%{{y}}</b><br>%{{x:,}} jobs<extra></extra>",
            showlegend=False,
        ), row=1, col=i + 1)

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Skill Co-occurrence — Top Skills and Their Most Common Partners",
        height=450,
    )
    fig.update_xaxes(gridcolor=GRID, color=TEXT, tickfont=dict(size=9))
    fig.update_yaxes(color=TEXT, tickfont=dict(size=9))
    return fig


# ─────────────────────────────────────────────
# CHART 06 — MONTHLY TREND LINE
# ─────────────────────────────────────────────

def chart_monthly_trend(df: pd.DataFrame) -> go.Figure:
    """Multi-line: total postings + top 6 skill trends by month."""
    monthly = (
        df.dropna(subset=["posted_date"])
        .groupby(df["posted_date"].dt.to_period("M"))
        .size()
        .reset_index(name="count")
    )
    monthly["period_str"] = monthly["posted_date"].astype(str)

    fig = go.Figure()

    # Total postings (filled area)
    fig.add_trace(go.Scatter(
        x=monthly["period_str"], y=monthly["count"],
        mode="lines+markers", name="Total Postings",
        line=dict(color=CYAN, width=3),
        marker=dict(size=10, color=CYAN, line=dict(color=BG, width=2)),
        fill="tozeroy", fillcolor="rgba(0,212,255,0.08)",
        hovertemplate="<b>Total</b> — %{x}<br>Postings: %{y:,}<extra></extra>",
    ))

    # Top 6 skill trends
    top6 = df[[c for c in SKILL_COLS if c in df.columns]].sum().nlargest(6).index.tolist()
    colors_t = [AMBER, GREEN, PURPLE, CORAL, TEAL, "#ff9f43"]

    for s, color in zip(top6, colors_t):
        st = (
            df.dropna(subset=["posted_date"])
            .groupby(df["posted_date"].dt.to_period("M"))[s]
            .sum().reset_index(name="count")
        )
        st["period_str"] = st["posted_date"].astype(str)
        lbl = SKILL_LABELS.get(s, s)

        fig.add_trace(go.Scatter(
            x=st["period_str"], y=st["count"],
            mode="lines+markers", name=lbl,
            line=dict(color=color, width=2, dash="dot"),
            marker=dict(size=7, color=color),
            hovertemplate=f"<b>{lbl}</b> — %{{x}}<br>%{{y:,}} jobs<extra></extra>",
        ))

    # ✅ Apply base layout FIRST
    fig.update_layout(**LAYOUT_BASE)

    # ✅ Then add custom stuff (safe, no conflict)
    fig.update_layout(
        title="◈ Monthly Job Posting Trends — Total + Top 6 Skills",
        xaxis=dict(title="Month", gridcolor=GRID, color=TEXT, tickangle=-20),
        yaxis=dict(title="Job Postings", gridcolor=GRID, color=TEXT),
        height=480,
        legend=dict(orientation="h", y=-0.25)  # optional, now safe
    )

    return fig


# ─────────────────────────────────────────────
# CHART 07 — SKILL × SENIORITY GROUPED BAR
# ─────────────────────────────────────────────

def chart_skill_by_seniority(df: pd.DataFrame) -> go.Figure:
    """Grouped bar: top 8 skills × 5 seniority levels."""
    top8   = df[[c for c in SKILL_COLS if c in df.columns]].sum().nlargest(8).index.tolist()
    levels = ["Junior", "Mid", "Senior", "Lead", "Principal"]
    colors = [GREEN, CYAN, AMBER, PURPLE, CORAL]

    fig = go.Figure()
    for i, lvl in enumerate(levels):
        sub = df[df["seniority_level"] == lvl]
        counts = [int(sub[s].sum()) for s in top8]
        fig.add_trace(go.Bar(
            name=lvl, x=[SKILL_LABELS.get(s, s) for s in top8],
            y=counts,
            marker_color=colors[i],
            hovertemplate=f"<b>{lvl}</b> — %{{x}}<br>%{{y:,}} postings<extra></extra>",
        ))

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Skill Demand by Seniority Level — Top 8 Skills",
        barmode="group",
        xaxis=dict(color=TEXT, tickangle=-30),
        yaxis=dict(title="Job Postings", gridcolor=GRID, color=TEXT),
        height=480,
    )
    return fig


# ─────────────────────────────────────────────
# CHART 08 — SALARY DISTRIBUTION
# ─────────────────────────────────────────────

def chart_salary_distribution(df: pd.DataFrame) -> go.Figure:
    """Violin + box + scatter for salary by seniority."""
    levels = ["Junior", "Mid", "Senior", "Lead", "Principal"]
    colors = [GREEN, CYAN, AMBER, PURPLE, CORAL]

    fig = go.Figure()
    for i, lvl in enumerate(levels):
        sub = df[df["seniority_level"] == lvl]["salary_mid_lpa"].dropna()
        if len(sub) < 2:
            continue
        fig.add_trace(go.Violin(
            y=sub, name=lvl, box_visible=True,
            meanline_visible=True,
            fillcolor=colors[i], opacity=0.65,
            line_color=colors[i],
            hovertemplate=f"<b>{lvl}</b><br>LPA: %{{y:.2f}}<extra></extra>",
        ))

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Salary Distribution by Seniority Level (LPA)",
        yaxis=dict(title="Salary (₹ Lakhs Per Annum)", gridcolor=GRID, color=TEXT),
        xaxis=dict(color=TEXT),
        height=450,
        violinmode="overlay",
    )
    return fig


# ─────────────────────────────────────────────
# CHART 09 — WORK MODE DONUT
# ─────────────────────────────────────────────

def chart_work_mode(df: pd.DataFrame) -> go.Figure:
    """Donut + employment type + platform — 3 donuts in a row."""
    fig = make_subplots(rows=1, cols=3, specs=[[{"type":"pie"}]*3],
                        subplot_titles=["Work Mode","Employment Type","Platform"])

    wm    = df["work_mode"].value_counts()
    et    = df["employment_type"].value_counts()
    pl    = df["source_platform"].value_counts()

    for i, (data, title_) in enumerate([(wm,""), (et,""), (pl,"")], 1):
        fig.add_trace(go.Pie(
            labels=data.index, values=data.values, hole=0.52,
            marker=dict(colors=PALETTE[:len(data)],
                        line=dict(color=BG, width=3)),
            textinfo="label+percent",
            textfont=dict(size=11, color=TEXT),
            hovertemplate="<b>%{label}</b><br>%{value:,} postings<br>%{percent}<extra></extra>",
        ), row=1, col=i)

    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Work Mode · Employment Type · Platform Split",
        height=380,
        showlegend=False,
    )
    return fig


# ─────────────────────────────────────────────
# CHART 10 — JOB TITLE DISTRIBUTION
# ─────────────────────────────────────────────

def chart_job_titles(df: pd.DataFrame) -> go.Figure:
    jt    = df["job_title"].value_counts().head(14).sort_values()
    colors= [PALETTE[i % len(PALETTE)] for i in range(len(jt))]

    fig = go.Figure(go.Bar(
        x=jt.values, y=jt.index, orientation="h",
        marker_color=colors,
        text=[f"  {v:,}" for v in jt.values],
        textposition="outside",
        textfont=dict(color=TEXT, size=10),
        hovertemplate="<b>%{y}</b><br>%{x:,} postings<extra></extra>",
    ))
    fig.update_layout(
        **LAYOUT_BASE,
        title="◈ Top 14 Job Titles by Posting Volume",
        xaxis=dict(title="Postings", gridcolor=GRID, color=TEXT),
        yaxis=dict(color=TEXT, tickfont=dict(size=10)),
        height=520,
    )
    return fig


# ─────────────────────────────────────────────
# SAVE ALL CHARTS
# ─────────────────────────────────────────────

def save_chart(fig: go.Figure, filename: str) -> None:
    path = OUTPUT_DIR / filename
    fig.write_html(
        str(path),
        include_plotlyjs="cdn",
        config={"responsive": True},
    )
    print(f"  ✅ {filename}")


def run_all_charts(df: pd.DataFrame) -> None:

    save_chart(chart_skill_frequency(df),   "chart_01_skill_frequency.html")
    save_chart(chart_skill_heatmap(df),     "chart_02_skill_heatmap.html")
    save_chart(chart_salary_heatmap(df),    "chart_03_salary_heatmap.html")
    save_chart(chart_geo_map(df),           "chart_04_geo_map.html")
    save_chart(chart_cooccurrence_bars(df), "chart_05_cooccurrence.html")
    save_chart(chart_monthly_trend(df),     "chart_06_monthly_trend.html")
    save_chart(chart_skill_by_seniority(df),"chart_07_skill_by_seniority.html")
    save_chart(chart_salary_distribution(df),"chart_08_salary_distribution.html")
    save_chart(chart_work_mode(df),         "chart_09_work_mode.html")
    save_chart(chart_job_titles(df),        "chart_10_job_titles.html")

    print("\n  ✅ All 10 charts generated in outputs/")
    print("  ▸ Open any .html file in your browser")
    print("  ▸ Or open member4_dashboard.html for the full interactive dashboard")


if __name__ == "__main__":
    df = load_data()
    run_all_charts(df)

    import webbrowser
    import os

    # Open the final dashboard automatically
    dashboard_path = os.path.abspath("../outputs/index.html")
    webbrowser.open(f"file://{dashboard_path}")
