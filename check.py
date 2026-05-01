import pandas as pd

chargers = pd.read_csv("data/raw/charging_stations.csv")

for col in chargers.columns:
    if "county" in col.lower():
        print(col)
