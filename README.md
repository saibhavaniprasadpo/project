# Sales Data Analysis and Visualization

## 📌 Overview
This project analyzes a **retail sales dataset** using Python to study **customer buying patterns**, identify **top-selling products**, and uncover **peak sales months**. The analysis is scoped strictly to historical data from **2021–2022** (no 2023 data).

## 🎯 Project Goals
- Clean and preprocess raw sales data (handle missing values and duplicates)
- Compute descriptive statistics and trend analyses
- Identify top-selling products and peak sales periods
- Visualize insights with bar charts, line plots, and heatmaps
- Offer actionable recommendations for seasonality and inventory planning

## 🧠 Methodology
### Data Preparation
- Remove duplicate records and coerce data types
- Impute missing values in categorical fields (*city*, *category*)
- Convert `order_date` to datetime and derive calendar features

### Analysis
- Summary metrics: total revenue, total profit, AOV, unique customers/products
- Trend analysis: monthly revenue/profit
- Basket-level insights: top products by revenue
- Temporal heatmap: revenue by month × day of week

## ⚙️ Tools and Technologies
- **Languages:** Python
- **Libraries:** pandas, NumPy, matplotlib
- **Environment:** Local (VSCode, Jupyter optional)

## 📊 Visualizations Produced
- **Monthly Revenue Trend (2021–2022)** → `reports/figures/monthly_revenue_trend.png`
- **Top Products by Revenue (2021–2022)** → `reports/figures/top_products.png`
- **Revenue Heatmap (Month × Day of Week)** → `reports/figures/revenue_month_dow_heatmap.png`

## ▶️ How to Run
```bash
# 1) Create a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run analysis (uses data/sales.csv, strictly 2021–2022)
python src/analyze.py
```
Outputs are saved under `reports/` and `reports/figures/`.

## 🗂️ Data
- File: `data/sales.csv`
- Coverage: **2021-01-01** to **2022-12-31**