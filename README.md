# ⚡ ChargeWise AI  
### EV Charging Infrastructure Forecasting Platform

ChargeWise AI is an end-to-end analytics platform that helps identify where electric vehicle (EV) charging stations should be expanded using EV population growth trends, predictive modeling, and county-level prioritization.

---

## 📌 Business Problem

As EV adoption rises, charging infrastructure often lags behind demand. Governments, utilities, and businesses need data-driven answers to:

- Which counties need chargers most urgently?
- Where is EV adoption growing fastest?
- Which regions should receive future investment?
- How can charging expansion be prioritized efficiently?

ChargeWise AI solves this using public EV population data and forecasting models.

---

## 🚀 Key Features

✅ Processed **280K+ electric vehicle records**  
✅ Cleaned and transformed raw government data  
✅ Built county-level EV demand intelligence model  
✅ Forecasted 2027 EV adoption growth  
✅ Ranked counties by charger expansion priority  
✅ Interactive Streamlit dashboard with KPI metrics and drilldowns

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Jupyter Notebook

---

## 📊 Dataset

Electric Vehicle Population Data (Washington State)

Fields used:

- County
- City
- Model Year
- Make / Model
- EV Type
- Electric Range
- Utility Region

---

## 🧠 Machine Learning / Analytics Logic

### Charger Priority Score Built Using:

- Current EV population
- Recent EV growth rate
- Average electric range

### Forecasting Model:

Linear Regression used to estimate county-level EV demand by 2027.

---

## 📈 Key Insights

- King County ranked highest charger priority region
- King County projected +7,238 EV growth by 2027
- Snohomish and Pierce counties showed strong future demand
- Rural counties revealed emerging charger expansion opportunities

---

## 🖥️ Dashboard Modules

### Executive KPIs

- Counties Modeled
- Top Priority County
- Highest Forecast Growth

### Visualizations

- Charger Priority Rankings
- 2027 EV Growth Forecast
- County Drilldown Metrics

---

## 📂 Project Structure

chargewise-ai/
│── data/
│── scripts/
│── dashboard/
│── outputs/
│── models/
│── README.md

---

## ▶️ How To Run

### Clone Repo

git clone <your-github-link>

cd chargewise-ai

### Install Dependencies

pip install -r requirements.txt

### Run Dashboard

streamlit run dashboard/app.py

---

## 💼 Resume Impact

This project demonstrates:

- End-to-end data science workflow
- Predictive modeling
- Business intelligence
- Product analytics thinking
- Dashboard development
- Real-world infrastructure planning

---

## 👤 Author

Sandeep Undurthi

