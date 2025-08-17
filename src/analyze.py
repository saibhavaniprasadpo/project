
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Remove duplicates
    df = df.drop_duplicates()
    # Basic missing value handling
    for col in ["city","category"]:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown")
    # Types
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])
    for c in ["unit_price","quantity","revenue","cost","profit"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["unit_price","quantity","revenue","cost","profit"])
    return df

def summarize(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame([{
        "orders": len(df),
        "unique_customers": df["customer_id"].nunique(),
        "unique_products": df["product"].nunique(),
        "total_revenue": df["revenue"].sum(),
        "total_profit": df["profit"].sum(),
        "avg_order_value": df["revenue"].mean(),
        "date_min": df["order_date"].min().date().isoformat(),
        "date_max": df["order_date"].max().date().isoformat(),
    }])

def monthly_trend(df: pd.DataFrame) -> pd.DataFrame:
    m = (df.set_index("order_date")
           .resample("MS")
           .agg({"revenue":"sum","profit":"sum"})
           .reset_index())
    m["month"] = m["order_date"].dt.strftime("%Y-%m")
    return m[["month","revenue","profit"]]

def top_products(df: pd.DataFrame, k=10) -> pd.DataFrame:
    return (df.groupby("product", as_index=False)["revenue"]
              .sum().sort_values("revenue", ascending=False).head(k))

def heatmap_month_dow(df: pd.DataFrame) -> pd.DataFrame:
    tmp = df.copy()
    tmp["month"] = tmp["order_date"].dt.month
    tmp["dow"] = tmp["order_date"].dt.dayofweek
    pivot = tmp.pivot_table(index="month", columns="dow", values="revenue", aggfunc="sum").fillna(0.0)
    return pivot

def plot_monthly_trend(m, out):
    plt.figure(figsize=(9,5))
    plt.plot(m["month"], m["revenue"], marker="o")
    plt.title("Monthly Revenue Trend (2021–2022)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(out)

def plot_top_products(tp, out):
    plt.figure(figsize=(9,5))
    plt.bar(tp["product"], tp["revenue"])
    plt.title("Top Products by Revenue (2021–2022)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(out)

def plot_heatmap(pivot, out):
    plt.figure(figsize=(8,5))
    plt.imshow(pivot.values, aspect="auto")
    plt.colorbar(label="Revenue")
    plt.title("Revenue by Month (rows) × Day of Week (cols)")
    plt.yticks(ticks=range(len(pivot.index)), labels=pivot.index)
    plt.xticks(ticks=range(len(pivot.columns)), labels=pivot.columns)
    plt.tight_layout()
    plt.savefig(out)

def main():
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "sales.csv"
    out_dir = root / "reports" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(data_path)
    df = clean_data(df)

    summary = summarize(df)
    monthly = monthly_trend(df)
    tp = top_products(df, k=10)
    pivot = heatmap_month_dow(df)

    # Save summaries
    (root / "reports").mkdir(parents=True, exist_ok=True)
    summary.to_csv(root / "reports" / "summary.csv", index=False)
    monthly.to_csv(root / "reports" / "monthly_trend.csv", index=False)
    tp.to_csv(root / "reports" / "top_products.csv", index=False)
    pivot.to_csv(root / "reports" / "heatmap_month_dow.csv")

    # Plots
    plot_monthly_trend(monthly, out_dir / "monthly_revenue_trend.png")
    plot_top_products(tp, out_dir / "top_products.png")
    plot_heatmap(pivot, out_dir / "revenue_month_dow_heatmap.png")

    print("Analysis complete for 2021–2022. See reports/ for outputs.")

if __name__ == "__main__":
    main()
