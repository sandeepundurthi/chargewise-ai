import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="ChargeWise AI", layout="wide")

st.title("⚡ ChargeWise AI")
st.subheader("EV Charging Infrastructure Forecasting Platform")

# Load data
priority = pd.read_csv("county_priority_scores.csv")
forecast = pd.read_csv("county_forecast_2027.csv")

# KPIs
col1, col2, col3 = st.columns(3)

col1.metric("Counties Modeled", len(priority))
col2.metric("Top Priority County", priority.iloc[0]["county"])
col3.metric("Highest Forecast Growth", int(forecast["expected_growth"].max()))

st.divider()

# Priority Ranking
st.header("🔋 Charging Priority Rankings")

fig1 = px.bar(
    priority.head(10),
    x="county",
    y="priority_score",
    title="Top Counties for Charger Expansion"
)

st.plotly_chart(fig1, use_container_width=True)

# Forecast Growth
st.header("📈 2027 EV Growth Forecast")

fig2 = px.bar(
    forecast.head(10),
    x="county",
    y="expected_growth",
    title="Expected EV Growth by 2027"
)

st.plotly_chart(fig2, use_container_width=True)

# County Drilldown
st.header("📍 County Drilldown")

county = st.selectbox(
    "Select County",
    sorted(priority["county"].unique())
)

p = priority[priority["county"] == county].iloc[0]
f = forecast[forecast["county"] == county].iloc[0]

c1, c2, c3 = st.columns(3)

c1.metric("Current EV Count", int(p["ev_count"]))
c2.metric("Priority Score", round(p["priority_score"], 3))
c3.metric("Forecast Growth", int(f["expected_growth"]))

st.dataframe(priority.sort_values("priority_score", ascending=False))
