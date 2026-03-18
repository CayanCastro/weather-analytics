import pandas as pd
from datetime import datetime, timedelta

def transform_data(data):
    hourly = data.get("hourly", {})

    df = pd.DataFrame({
        "datetime": hourly.get("time", []),
        "temperature": hourly.get("temperature_2m", []),
        "precipitation": hourly.get("precipitation", []),
        "wind_speed": hourly.get("windspeed_10m", [])
    })

    df["datetime"] = pd.to_datetime(df["datetime"])
    df.columns = [col.lower() for col in df.columns]
    df = df.sort_values(by="datetime")
    df = df.dropna()

    return df


from datetime import datetime, timedelta

def filter_window_7_days(df):
    now = datetime.now()

    start_date = now - timedelta(days=7)
    end_date = now + timedelta(days=7)

    df_filtered = df[
        (df["datetime"] >= start_date) &
        (df["datetime"] <= end_date)
    ]

    return df_filtered