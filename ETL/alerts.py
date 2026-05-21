import pandas as pd
import urllib

from sqlalchemy import create_engine

# ======================================
# SQL CONNECTION
# ======================================

server = "localhost\\TEW_SQLEXPRESS"
database = "finance_db"

params = urllib.parse.quote_plus(

    f"DRIVER=ODBC Driver 17 for SQL Server;"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"Trusted_Connection=yes;"
)

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}"
)

# ======================================
# LOAD KPI DATA
# ======================================

query = """

SELECT *
FROM dbo.kpi_metrics

"""

df = pd.read_sql(query, engine)
df = df.dropna(subset=["timestamp"])
df = df.dropna(
    subset=["daily_return", "volatility"]
)

print("KPI data loaded")

# ======================================
# ALERT STORAGE
# ======================================

alerts = []

# ======================================
# DETECT ALERTS
# ======================================

for index, row in df.iterrows():

    # PRICE DROP ALERT

    if pd.notnull(row["daily_return"]):

        if row["daily_return"] < -0.02:

            alerts.append({

                "asset": row["asset"],

                "alert_type": "PRICE_DROP",

                "alert_value": row["daily_return"],

                "timestamp": row["timestamp"]

            })

    # STRONG GAIN ALERT

    if pd.notnull(row["daily_return"]):

        if row["daily_return"] > 0.02:

            alerts.append({

                "asset": row["asset"],

                "alert_type": "STRONG_GAIN",

                "alert_value": row["daily_return"],

                "timestamp": row["timestamp"]

            })

    # HIGH VOLATILITY ALERT

    if pd.notnull(row["volatility"]):

        if row["volatility"] > 0.02:

            alerts.append({

                "asset": row["asset"],

                "alert_type": "HIGH_VOLATILITY",

                "alert_value": row["volatility"],

                "timestamp": row["timestamp"]

            })

# ======================================
# CREATE ALERT DATAFRAME
# ======================================

alerts_df = pd.DataFrame(alerts)

# ======================================
# DISPLAY ALERTS
# ======================================

print("\nGenerated Alerts")
print(alerts_df)

# ======================================
# LOAD INTO SQL
# ======================================

if not alerts_df.empty:

    alerts_df.to_sql(

        "alerts",

        con=engine,

        if_exists="append",

        index=False

    )

    print("\nAlerts inserted successfully!")

else:

    print("\nNo alerts generated")