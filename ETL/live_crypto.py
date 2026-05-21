import requests
import pandas as pd
from datetime import datetime
import time
import os

# ============================================
# CREATE DATA FOLDER IF NOT EXISTS
# ============================================

os.makedirs("data", exist_ok=True)

# ============================================
# CSV FILE PATH
# ============================================

csv_path = "data/live_crypto_data.csv"

# ============================================
# START LIVE LOOP
# ============================================

while True:

    try:

        print("\nFetching live crypto data...")

        # ============================================
        # API URL
        # ============================================

        url = "https://api.coingecko.com/api/v3/coins/markets"

        # ============================================
        # API PARAMETERS
        # ============================================

        params = {
            "vs_currency": "usd",
            "ids": "bitcoin,ethereum,ripple,tether,binancecoin"
        }

        # ============================================
        # FETCH DATA
        # ============================================

        response = requests.get(url, params=params)

        data = response.json()

        # ============================================
        # STORE ROWS
        # ============================================

        rows = []

        current_time = datetime.now()

        # ============================================
        # LOOP THROUGH COINS
        # ============================================

        for coin in data:

            rows.append({

                "timestamp": current_time,

                "asset": coin["symbol"].upper(),

                "price": coin["current_price"],

                "market_cap": coin["market_cap"],

                "volume": coin["total_volume"],

                "percent_change_24h": coin["price_change_percentage_24h"]

            })

        # ============================================
        # NEW DATAFRAME
        # ============================================

        new_df = pd.DataFrame(rows)

        # ============================================
        # APPEND OLD DATA IF FILE EXISTS
        # ============================================

        if os.path.exists(csv_path):

            try:

                old_df = pd.read_csv(csv_path)

                final_df = pd.concat(
                    [old_df, new_df],
                    ignore_index=True
                )

            except Exception as e:

                print("CSV read issue:", e)

                final_df = new_df

        else:

            final_df = new_df

        # ============================================
        # REMOVE DUPLICATES
        # ============================================

        final_df.drop_duplicates(
            subset=["timestamp", "asset"],
            inplace=True
        )

        # ============================================
        # SAVE UPDATED CSV
        # ============================================

        final_df.to_csv(csv_path, index=False)

        # ============================================
        # SUCCESS MESSAGE
        # ============================================

        print("Live crypto data updated successfully!")

        print(f"Total Rows: {len(final_df)}")

        print(f"Last Updated: {current_time}")

        # ============================================
        # WAIT 60 SECONDS
        # ============================================

        time.sleep(60)

    except Exception as e:

        print("ERROR:", e)

        print("Retrying in 60 seconds...")

        time.sleep(60)