"""
Bluestock Mutual Fund Capstone

Author: Sagar

Description:
This script is part of the ETL pipeline.
"""

import requests
import pandas as pd
from pathlib import Path

output_folder = Path("../data/raw/live_nav")
output_folder.mkdir(exist_ok=True)

funds = {
    "125497": "HDFC_Top100",
    "119551": "SBI_Bluechip",
    "120503": "ICICI_Bluechip",
    "118632": "Nippon_LargeCap",
    "119092": "Axis_Bluechip",
    "120841": "Kotak_Bluechip"
}

for code, name in funds.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        df = pd.DataFrame(data["data"])

        df.to_csv(
            output_folder / f"{name}.csv",
            index=False
        )

        print(f"{name} downloaded successfully")

    else:
        print(f"Failed for {name}")