import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

df = pd.read_csv("data/processed/data_cleaned.csv")

# WA only
df = df[df["state"] == "WA"].copy()

# Count registrations by county + year
yearly = (
    df.groupby(["county", "model_year"])
      .size()
      .reset_index(name="ev_count")
)

results = []

for county in yearly["county"].unique():
    temp = yearly[yearly["county"] == county].copy()

    # Need enough history
    if len(temp) >= 4:
        X = temp[["model_year"]]
        y = temp["ev_count"]

        model = LinearRegression()
        model.fit(X, y)

        pred_2027 = model.predict([[2027]])[0]
        pred_2027 = max(0, round(pred_2027))

        latest = temp.sort_values("model_year").iloc[-1]["ev_count"]

        growth = pred_2027 - latest

        results.append({
            "county": county,
            "latest_year_count": int(latest),
            "predicted_2027_count": int(pred_2027),
            "expected_growth": int(growth)
        })

forecast = pd.DataFrame(results)

forecast = forecast.sort_values(
    "predicted_2027_count",
    ascending=False
)

print("="*60)
print("2027 EV COUNTY FORECAST")
print("="*60)
print(forecast.head(15))

forecast.to_csv("county_forecast_2027.csv", index=False)

print("\nSaved: county_forecast_2027.csv")
