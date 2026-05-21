import requests
import pandas as pd
from dotenv import load_dotenv
import os
import urllib
import schedule
import time

from sqlalchemy import create_engine
from datetime import datetime

# =========================
# LOAD ENV VARIABLES
# =========================

load_dotenv()

API_KEY = os.getenv("CMC_API_KEY")

# =========================
# SQL CONNECTION
# =========================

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

# =========================
# MAIN ETL FUNCTION
# =========================

def fetch_and_store():

    print("Fetching live market data...")

    url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"

    headers = {
        "Accepts": "application/json",
        "X-CMC_PRO_API_KEY": API_KEY
    }

    parameters = {
        "start": "1",
        "limit": "5",
        "convert": "USD"
    }

    response = requests.get(
        url,
        headers=headers,
        params=parameters
    )

    data = response.json()

    records = []

    for crypto in data["data"]:

        records.append({

            "asset": crypto["symbol"],

            "price": crypto["quote"]["USD"]["price"],

            "volume": crypto["quote"]["USD"]["volume_24h"],

            "market_cap": crypto["quote"]["USD"]["market_cap"],

            "percent_change_24h":
                crypto["quote"]["USD"]["percent_change_24h"],

            "timestamp": datetime.now()

        })

    df = pd.DataFrame(records)

    print(df)

    # LOAD INTO SQL

    df.to_sql(
        "market_data",
        con=engine,
        if_exists="append",
        index=False
    )

    print("Data inserted successfully!")
    print("-" * 50)

# =========================
# SCHEDULER
# =========================

schedule.every(1).minutes.do(fetch_and_store)

# =========================
# RUN LOOP
# =========================

print("ETL Pipeline Running...")

fetch_and_store()

while True:

    schedule.run_pending()

    time.sleep(1)