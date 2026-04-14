"""
COVID-19 Data Analysis Dashboard
Author: Prasad
Description: Analyzes and visualizes COVID-19 trends using Python
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import numpy as np
import os

# ── Config ─────────────────────────────────────────────────────────────────
OUTPUT_DIR = "charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams["figure.dpi"] = 120

# ── Sample Dataset (replace with real CSV from Our World in Data) ──────────
def load_data():
    """
    Load COVID-19 data.
    Replace this with:
        df = pd.read_csv("data/owid-covid-data.csv")
    Dataset: https://ourworldindata.org/covid-deaths
    """
    np.random.seed(42)
    dates = pd.date_range(start="2021-01-01", periods=365, freq="D")
    countries = ["India", "USA", "Brazil", "UK", "Germany"]

    rows = []
    for country in countries:
        base = np.random.randint(1000, 10000)
        cases = np.abs(np.cumsum(np.random.randint(100, base, size=365)))
        deaths = (cases * np.random.uniform(0.01, 0.03)).astype(int)
        vaccinations = np.cumsum(np.random.randint(50000, 500000, size=365))
        for i, date in enumerate(dates):
            rows.append({
                "date": date,
                "country": country,
                "new_cases": max(0, int(cases[i] - (cases[i-1] if i > 0 else 0))),
                "total_cases": cases[i],
                "total_deaths": deaths[i],
                "total_vaccinations": vaccinations[i],
            })

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")
    df["death_rate"] = (df["total_deaths"] / df["total_cases"] * 100).round(2)
    return df


# ── Analysis Functions ─────────────────────────────────────────────────────
def summary_stats(df):
    print("\n" + "="*50)
    print("  COVID-19 DATA SUMMARY")
    print("="*50)
    latest = df.groupby("country").last().reset_index()
    for _, row in latest.iterrows():
        print(f"\n{row['country']}")
        print(f"  Total Cases      : {row['total_cases']:,}")
        print(f"  Total Deaths     : {row['total_deaths']:,}")
        print(f"  Death Rate       : {row['death_rate']}%")
        print(f"  Vaccinations     : {row['total_vaccinations']:,}")
    print("="*50)


def plot_dashboard(df):
    fig = plt.figure(figsize=(18, 12))
    fig.suptitle("COVID-19 Global Analysis Dashboard", fontsize=18, fontweight="bold", y=0.98)
    gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

    colors = sns.color_palette("muted", 5)
    countries = df["country"].unique()

    # 1. Total cases over time (line chart)
    ax1 = fig.add_subplot(gs[0, :2])
    for i, country in enumerate(countries):
        subset = df[df["country"] == country]
        ax1.plot(subset["date"], subset["total_cases"], label=country, color=colors[i], linewidth=1.8)
    ax1.set_title("Total Cases Over Time", fontweight="bold")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Total Cases")
    ax1.legend(fontsize=9)
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x):,}"))

    # 2. Death rate comparison (bar chart)
    ax2 = fig.add_subplot(gs[0, 2])
    latest = df.groupby("country").last().reset_index()
    bars = ax2.bar(latest["country"], latest["death_rate"], color=colors, edgecolor="white")
    ax2.set_title("Death Rate by Country (%)", fontweight="bold")
    ax2.set_xlabel("Country")
    ax2.set_ylabel("Death Rate (%)")
    ax2.set_xticklabels(latest["country"], rotation=20, ha="right", fontsize=9)
    for bar, val in zip(bars, latest["death_rate"]):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
                 f"{val}%", ha="center", va="bottom", fontsize=8)

    # 3. Monthly new cases heatmap
    ax3 = fig.add_subplot(gs[1, :2])
    pivot = df.pivot_table(values="new_cases", index="country", columns="month", aggfunc="sum")
    pivot.columns = [str(c) for c in pivot.columns]
    display_cols = list(pivot.columns)[-6:]
    sns.heatmap(pivot[display_cols], ax=ax3, cmap="YlOrRd", linewidths=0.5,
                fmt=".0f", annot=True, annot_kws={"size": 8}, cbar_kws={"label": "New Cases"})
    ax3.set_title("Monthly New Cases Heatmap (Last 6 Months)", fontweight="bold")
    ax3.set_xlabel("Month")
    ax3.set_ylabel("Country")
    ax3.tick_params(axis="x", rotation=30)

    # 4. Vaccination progress (horizontal bar)
    ax4 = fig.add_subplot(gs[1, 2])
    latest_sorted = latest.sort_values("total_vaccinations", ascending=True)
    ax4.barh(latest_sorted["country"], latest_sorted["total_vaccinations"],
             color=colors[::-1], edgecolor="white")
    ax4.set_title("Total Vaccinations", fontweight="bold")
    ax4.set_xlabel("Vaccinations")
    ax4.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x/1e6)}M"))

    path = os.path.join(OUTPUT_DIR, "covid_dashboard.png")
    plt.savefig(path, bbox_inches="tight", facecolor="white")
    print(f"\nDashboard saved → {path}")
    plt.show()


def plot_country_deep_dive(df, country="India"):
    subset = df[df["country"] == country].copy()

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle(f"Deep Dive: {country}", fontsize=14, fontweight="bold")

    # Daily new cases with 7-day rolling average
    axes[0].bar(subset["date"], subset["new_cases"], color="#90caf9", alpha=0.6, label="Daily cases")
    rolling = subset["new_cases"].rolling(7).mean()
    axes[0].plot(subset["date"], rolling, color="#1565c0", linewidth=2, label="7-day avg")
    axes[0].set_title("Daily New Cases")
    axes[0].set_xlabel("Date")
    axes[0].set_ylabel("Cases")
    axes[0].legend()
    axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x):,}"))

    # Vaccination growth
    axes[1].fill_between(subset["date"], subset["total_vaccinations"],
                         color="#a5d6a7", alpha=0.7)
    axes[1].plot(subset["date"], subset["total_vaccinations"], color="#2e7d32", linewidth=1.5)
    axes[1].set_title("Cumulative Vaccinations")
    axes[1].set_xlabel("Date")
    axes[1].set_ylabel("Total Vaccinations")
    axes[1].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{int(x/1e6)}M"))

    path = os.path.join(OUTPUT_DIR, f"{country.lower()}_deep_dive.png")
    plt.tight_layout()
    plt.savefig(path, bbox_inches="tight", facecolor="white")
    print(f"Deep dive chart saved → {path}")
    plt.show()


# ── Main ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Loading data...")
    df = load_data()

    print("Running analysis...")
    summary_stats(df)

    print("Generating dashboard...")
    plot_dashboard(df)

    print("Generating country deep dive...")
    plot_country_deep_dive(df, country="India")

    print("\nDone! Check the 'charts/' folder for output images.")
