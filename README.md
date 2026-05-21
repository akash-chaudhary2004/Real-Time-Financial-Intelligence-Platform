# 🚀 Real-Time Financial Intelligence Platform

## 📌 Project Overview

A production-style cryptocurrency analytics dashboard built using:

- Power BI
- Python
- SQL
- Pandas
- CoinGecko API

This platform simulates a real-time financial intelligence monitoring system for tracking cryptocurrency market performance, market movers, live KPIs, and volume analytics.

---

# 🌐 Live Dashboard

👉 [View Live Power BI Dashboard](https://app.powerbi.com/view?r=eyJrIjoiMmU4Yjc1NGMtYmRmOC00YTQzLWE4MTYtZGI4ZjQyZjA4N2NhIiwidCI6Ijg0MWU5OTFmLTE3MzAtNDMzZi04MmJhLWVhNzg5NTAwNGZmYSJ9)

---

# 📊 Dashboard Features

✅ Real-time cryptocurrency monitoring  
✅ Automated ETL pipeline using Python  
✅ Dynamic KPI cards  
✅ Live BTC trend analysis  
✅ Top market movers tracking  
✅ Top volume assets monitoring  
✅ Interactive slicers and filters  
✅ Dynamic chart titles and formatting  
✅ Professional dark-theme dashboard UI  
✅ Historical data appending for trend analysis  

---

# 📷 Dashboard Screenshots

## 🔹 Dashboard Overview

![Dashboard Overview](images/dashboard_overview.png)

---

## 🔹 BTC Live Trend

![BTC Chart](images/btc_chart.png)

---

## 🔹 USDT Trend Analysis

![USDT Chart](images/usdt_chart.png)

---

## 🔹 Market Movers

![Market Movers](images/market_movers.png)

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | ETL Automation |
| Pandas | Data Processing |
| Requests API | Live Data Fetching |
| Power BI | Dashboard Development |
| SQL | Data Querying |
| CoinGecko API | Cryptocurrency Data |
| GitHub | Version Control |

---

# ⚙️ ETL Workflow

The ETL pipeline performs:

1. Fetching live crypto data every 60 seconds
2. Processing and transforming data
3. Appending historical records
4. Saving updated data into CSV
5. Power BI visualizing latest insights

---

# 📂 Project Structure

```bash
Real-Time-Financial-Intelligence-Platform/
│
├── data/
│   └── live_crypto_data.csv
│
├── ETL/
│   ├── live_crypto.py
│   ├── alerts.py
│   ├── ingest.py
│   └── kpi_engine.py
│
├── images/
│   ├── dashboard_overview.png
│   ├── btc_chart.png
│   ├── usdt_chart.png
│   └── market_movers.png
│
├── Power BI/
│   └── Real_Time_Financial_Intelligence_Platform.pbix
│
├── sql/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🚀 How To Run

## 1️⃣ Activate Environment

```bash
venv\Scripts\activate
```

## 2️⃣ Run Live ETL Pipeline

```bash
python ETL/live_crypto.py
```

## 3️⃣ Open Power BI Dashboard

Open the `.pbix` file inside:

```bash
Power BI/
```

---

# 📈 Future Enhancements

- Candlestick charts
- AI anomaly detection
- Streamlit deployment
- Azure cloud integration
- Real-time streaming architecture
- Predictive analytics models

---

# 💼 Resume Project Highlights

- Built a real-time financial intelligence dashboard using Power BI and Python.
- Engineered automated ETL workflows for live cryptocurrency analytics.
- Developed dynamic KPI monitoring and market movement tracking.
- Implemented historical data appending for time-series analysis.

---

# 👨‍💻 Author

Akash Chaudhary

Aspiring Data Analyst | Power BI Developer | Business Intelligence Enthusiast
