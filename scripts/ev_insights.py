import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("data/processed/data_cleaned.csv")

# Focus project on Washington State
df = df[df["state"] == "WA"].copy()

print("="*60)
print("WASHINGTON EV DATA")
print("="*60)
print("Rows:", df.shape[0])
print("Counties:", df["county"].nunique())

# County EV count
county_counts = (
    df.groupby("county")
      .size()
      .reset_index(name="ev_count")
)

# New EV count: 2023+ model years
new_ev = (
    df[df["model_year"] >= 2023]
    .groupby("county")
    .size()
    .reset_index(name="new_ev_count")
)

county_summary = county_counts.merge(new_ev, on="county", how="left")
county_summary["new_ev_count"] = county_summary["new_ev_count"].fillna(0)

county_summary["growth_ratio"] = (
    county_summary["new_ev_count"] / county_summary["ev_count"]
).round(3)

# Average range
range_df = (
    df.groupby("county")["electric_range"]
      .mean()
      .reset_index(name="avg_range")
)

county_summary = county_summary.merge(range_df, on="county", how="left")

# Remove very small counties from decision ranking
county_summary["eligible_for_priority"] = county_summary["ev_count"] >= 100

eligible = county_summary[county_summary["eligible_for_priority"]].copy()

# Normalize features
scaler = MinMaxScaler()

eligible[["ev_count_score", "growth_score", "range_score"]] = scaler.fit_transform(
    eligible[["ev_count", "growth_ratio", "avg_range"]]
)

# Charger Priority Score
eligible["priority_score"] = (
    eligible["ev_count_score"] * 0.50 +
    eligible["growth_score"] * 0.35 +
    eligible["range_score"] * 0.15
).round(4)

eligible = eligible.sort_values("priority_score", ascending=False)

print("\n" + "="*60)
print("TOP CHARGING PRIORITY COUNTIES")
print("="*60)
print(
    eligible[
        [
            "county",
            "ev_count",
            "new_ev_count",
            "growth_ratio",
            "avg_range",
            "priority_score"
        ]
    ].head(15)
)

eligible.to_csv("county_priority_scores.csv", index=False)

print("\nSaved: county_priority_scores.csv")
