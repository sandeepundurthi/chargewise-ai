import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# -------------------------
# Load files
# -------------------------
ev = pd.read_csv("data/processed/data_cleaned.csv")
forecast = pd.read_csv("county_forecast_2027.csv")
priority = pd.read_csv("county_priority_scores.csv")
chargers = pd.read_csv("data/raw/charging_stations.csv")

# -------------------------
# Filter WA EV data
# -------------------------
ev = ev[ev["state"] == "WA"].copy()

# Standardize ZIP fields
ev["zip_code"] = ev["postal_code"].fillna(0).astype(int).astype(str).str.zfill(5)

# Detect charger ZIP column
zip_col = None
for col in chargers.columns:
    if col.strip().lower() in ["zip", "zipcode", "postal code", "postal_code"]:
        zip_col = col
        break

if zip_col is None:
    raise Exception("No ZIP column found in charger dataset.")

chargers["zip_code"] = chargers[zip_col].fillna(0).astype(int).astype(str).str.zfill(5)

# -------------------------
# Build ZIP to county map from EV data
# -------------------------
zip_county_map = (
    ev.groupby("zip_code")["county"]
      .agg(lambda x: x.value_counts().index[0])
      .reset_index()
)

chargers = chargers.merge(zip_county_map, on="zip_code", how="left")
chargers["county"] = chargers["county"].fillna("Unknown")

# -------------------------
# EV county counts
# -------------------------
ev_counts = (
    ev.groupby("county")
      .size()
      .reset_index(name="current_ev_count")
)

# -------------------------
# Charger port columns
# -------------------------
for c in ["EV Level1 EVSE Num", "EV Level2 EVSE Num", "EV DC Fast Count"]:
    if c not in chargers.columns:
        chargers[c] = 0

chargers["total_ports"] = (
    chargers["EV Level1 EVSE Num"].fillna(0) +
    chargers["EV Level2 EVSE Num"].fillna(0) +
    chargers["EV DC Fast Count"].fillna(0)
)

# If total_ports is 0, count station as 1 charging location
chargers["total_ports"] = np.where(
    chargers["total_ports"] > 0,
    chargers["total_ports"],
    1
)

# -------------------------
# Charger supply by county
# -------------------------
charger_counts = (
    chargers[chargers["county"] != "Unknown"]
    .groupby("county")["total_ports"]
    .sum()
    .reset_index(name="charger_ports")
)

# -------------------------
# Merge all sources
# -------------------------
df = ev_counts.merge(charger_counts, on="county", how="left")
df = df.merge(forecast[["county", "predicted_2027_count"]], on="county", how="left")
df = df.merge(priority[["county", "priority_score"]], on="county", how="left")

df["charger_ports"] = df["charger_ports"].fillna(0)
df["predicted_2027_count"] = df["predicted_2027_count"].fillna(df["current_ev_count"])
df["priority_score"] = df["priority_score"].fillna(0)

# -------------------------
# Infrastructure gap metrics
# -------------------------
df["ev_per_port"] = np.where(
    df["charger_ports"] > 0,
    df["current_ev_count"] / df["charger_ports"],
    df["current_ev_count"]
)

df["forecast_ev_per_port"] = np.where(
    df["charger_ports"] > 0,
    df["predicted_2027_count"] / df["charger_ports"],
    df["predicted_2027_count"]
)

# -------------------------
# Normalize and score
# -------------------------
features = df[["ev_per_port", "forecast_ev_per_port", "priority_score"]]

scaler = MinMaxScaler()
scaled = scaler.fit_transform(features)

df["infra_gap_score"] = (
    scaled[:, 0] * 0.35 +
    scaled[:, 1] * 0.45 +
    scaled[:, 2] * 0.20
).round(4)

df = df.sort_values("infra_gap_score", ascending=False)

df.to_csv("county_infrastructure_gap.csv", index=False)

print("=" * 60)
print("TOP INFRASTRUCTURE GAP COUNTIES")
print("=" * 60)
print(df.head(15))

print("\nSaved: county_infrastructure_gap.csv")
