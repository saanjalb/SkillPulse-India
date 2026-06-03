# Job Market Skill Demand Analysis — India (Oct 2025–Apr 2026)

An end-to-end data science project analyzing the **Data Engineering job market in India**. Covers web scraping, EDA, ML-based classification and time-series forecasting, and an interactive dashboard.

---

## 📁 Project Structure

```
JobMarketML/
├── data/                          # Cleaned datasets (single source of truth)
│   ├── job_market_data_clean_final.csv   # 10,000+ scraped job postings
│   ├── monthly_skill_trends.csv          # Monthly demand per skill
│   └── future_forecast.csv               # ARIMA forecast output
│
├── eda/                           # Exploratory Data Analysis
│   ├── eda_notebook.ipynb
│   ├── eda_notebook.py
│   ├── EDA_Report.docx
│   └── chart_01 … chart_15.png    # 15 EDA visualizations
│
├── ml/                            # Machine Learning models & outputs
│   ├── ML_Notebook.ipynb
│   ├── ml_analysis.py
│   ├── ML_Report.docx
│   ├── all_metrics.json            # Classification & forecasting metrics
│   ├── confusion_matrices.png
│   ├── feature_importance.png
│   ├── roc_curves.png
│   └── ts_forecasting_all_skills.png
│
└── dashboard/                     # Interactive web dashboard (Flask + JS)
    ├── index.html
    ├── dashboard.css
    ├── dashboard.js
    ├── ml_integration.js
    ├── app.py                      # Flask backend
    ├── visualizations.py
    ├── csv_to_json.py
    └── forecast.json
```

---

## 🔍 Project Phases

### 1. Data Collection
- Scraped 10,000+ job listings from LinkedIn, Indeed, and Naukri using **BeautifulSoup** and **Selenium**
- Cleaned and standardized: handled missing values, duplicates, and inconsistent formats

### 2. Exploratory Data Analysis
15 visualizations covering skill frequency, seniority breakdown, salary distribution, platform-wise postings, work mode trends, and monthly hiring patterns.

### 3. Machine Learning

**Hot-Skill Classification** (is a skill "in demand"?):

| Model | CV Accuracy | AUC-ROC |
|---|---|---|
| Logistic Regression | 98.27% | 0.9903 |
| Random Forest | 98.33% | 0.9943 |
| **Gradient Boosting** | **98.62%** | **0.9955** |

**Time-Series Forecasting** (monthly skill demand):
- **ARIMA(1,1,0)** — implemented from scratch using OLS; outperformed Prophet-style on short-horizon sparse data
- **Prophet-style** — Fourier trend decomposition (linear trend + annual seasonality via OLS)
- ARIMA achieved lower MAPE (39–52%) vs Prophet (80–114%) on 5-point training series

### 4. Dashboard
Interactive web app (Flask + HTML/CSS/JS) with filters for skill demand, forecasts, and salary trends.

---

## 🛠 Tech Stack
`Python` · `Scikit-learn` · `Pandas` · `NumPy` · `Matplotlib` · `spaCy` · `NLTK` · `BeautifulSoup` · `Selenium` · `Flask` · `Power BI`

---

## ▶️ Running the Dashboard

```bash
cd dashboard
pip install flask pandas
python app.py
# Open http://localhost:5000
```

---

## 👤 Author
**Saanjal Bhende** — B.Tech IT, MKSSS's Cummins College of Engineering, Pune  
[LinkedIn](https://linkedin.com/in/saanjal-bhende) · [GitHub](https://github.com/saanjalb)
