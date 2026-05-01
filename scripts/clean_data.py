import pandas as pd
import numpy as np

# Load raw data
df = pd.read_csv("data/raw/Electric_Vehicle_Population_Data.csv")

print("Original Shape:", df.shape)

# -------------------------
# Standardize column names
# -------------------------
df.columns = (
    df.columns.str.strip()
              .str.lower()
              .str.replace(" ", "_")
              .str.replace("(", "", regex=False)
              .str.replace(")", "", regex=False)
              .str.replace("-", "_")
)

# -------------------------
# Remove duplicates
# -------------------------
df = df.drop_duplicates()

# -------------------------
# Fill missing location data
# -------------------------
df["county"] = df["county"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# -------------------------
# Fix numeric columns
# -------------------------
df["electric_range"] = df["electric_range"].fillna(0)
df["postal_code"] = df["postal_code"].fillna(0)

# -------------------------
# Remove invalid years
# -------------------------
df = df[(df["model_year"] >= 2000) & (df["model_year"] <= 2026)]

# -------------------------
# Standardize make names
# -------------------------
df["make"] = df["make"].str.upper().str.strip()

# -------------------------
# Create new features
# -------------------------

# Vehicle age
df["vehicle_age"] = 2026 - df["model_year"]

# EV category simplified
df["ev_category"] = np.where(
    df["electric_vehicle_type"].str.contains("Battery", case=False),
    "BEV",
    "PHEV"
)

# Range buckets
df["range_bucket"] = pd.cut(
    df["electric_range"],
    bins=[-1, 0, 100, 250, 1000],
    labels=["Unknown", "Low", "Medium", "High"]
)

# Save cleaned file
df.to_csv("data_cleaned.csv", index=False)

print("Cleaned Shape:", df.shape)
print("\nSaved: data_cleaned.csv")

print("\nTop Counties:")
print(df["county"].value_counts().head(10))

print("\nTop Makes:")
print(df["make"].value_counts().head(10))
