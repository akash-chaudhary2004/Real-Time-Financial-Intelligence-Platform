import pandas as pd
import urllib

from sqlalchemy import create_engine

# ======================================
# SQL SERVER CONNECTION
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
# LOAD MARKET DATA
# ======================================

query = """

SELECT *
FROM dbo.market_data
ORDER BY timestamp

"""

df = pd.read_sql(query, engine)

print("Market data loaded successfully")

# ======================================
# DAILY RETURN
# ======================================

df["daily_return"] = (

    df.groupby("asset")["price"]

    .pct_change()

)

# ======================================
# MOVING AVERAGE
# ======================================

df["moving_avg"] = (

    df.groupby("asset")["price"]

    .rolling(window=3)

    .mean()

    .reset_index(0, drop=True)

)

# ======================================
# VOLATILITY
# ======================================

df["volatility"] = (

    df.groupby("asset")["daily_return"]

    .rolling(window=3)

    .std()

    .reset_index(0, drop=True)

)

# ======================================
# RISK SCORE
# ======================================

df["risk_score"] = (

    df["volatility"] * 100

)

# ======================================
# TOP GAINERS / LOSERS
# ======================================

latest_data = (

    df.sort_values("timestamp")

    .groupby("asset")

    .tail(1)

)

# TOP GAINERS

top_gainers = (

    latest_data

    .sort_values(
        by="percent_change_24h",
        ascending=False
    )

    .head(3)

)

# TOP LOSERS

top_losers = (

    latest_data

    .sort_values(
        by="percent_change_24h",
        ascending=True
    )

    .head(3)

)

# ======================================
# DISPLAY RESULTS
# ======================================

print("\n==============================")
print("TOP GAINERS")
print("==============================")

print(top_gainers[[

    "asset",
    "percent_change_24h"

]])

print("\n==============================")
print("TOP LOSERS")
print("==============================")

print(top_losers[[

    "asset",
    "percent_change_24h"

]])

# ======================================
# FINAL KPI TABLE
# ======================================

kpi_df = df[[

    "asset",
    "timestamp",
    "daily_return",
    "moving_avg",
    "volatility",
    "risk_score"

]]

# ======================================
# LOAD INTO SQL
# ======================================

kpi_df.to_sql(

    "kpi_metrics",

    con=engine,

    if_exists="append",

    index=False

)

print("\nKPI metrics inserted successfully!")