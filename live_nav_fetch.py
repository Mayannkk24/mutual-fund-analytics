import requests
import pandas as pd
import os

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# Mutual fund scheme codes
schemes = {
    "hdfc_top100": 125497,
    "sbi_bluechip": 119551,
    "icici_bluechip": 120503,
    "nippon_largecap": 118632,
    "axis_bluechip": 119092,
    "kotak_bluechip": 120841
}

# Fetch NAV data and save as CSV
for name, code in schemes.items():

    print(f"Fetching {name}...")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        nav_df.to_csv(
            f"data/raw/{name}.csv",
            index=False
        )

        print(f"Saved: {name}.csv")

    else:
        print(f"Failed to fetch {name}")

print("\nAll NAV files downloaded successfully!")