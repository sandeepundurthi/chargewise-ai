import pandas as pd

chargers = pd.read_csv("data/raw/charging_stations.csv")

print("=" * 60)
print("CHARGING STATION DATA")
print("=" * 60)
print("Shape:", chargers.shape)

print("\nColumns:")
print(chargers.columns.tolist())

print("\nMissing Values:")
print(chargers.isnull().sum().sort_values(ascending=False).head(25))

print("\nFirst 5 Rows:")
print(chargers.head())
