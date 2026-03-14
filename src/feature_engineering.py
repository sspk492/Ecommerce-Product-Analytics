import numpy as np
import pandas as pd
from config import CLEANED_DATA_PATH

def add_features():
    df = pd.read_csv(CLEANED_DATA_PATH)
    df["event_time"] = pd.to_datetime(df["event_time"])

    df["event_date"] = df["event_time"].dt.date
    df["event_month"] = df["event_time"].dt.to_period("M").astype(str)
    df["event_hour"] = df["event_time"].dt.hour
    df["day_of_week"] = df["event_time"].dt.day_name()

    df["is_view"] = np.where(df["event_type"] == "view", 1, 0)
    df["is_cart"] = np.where(df["event_type"] == "cart", 1, 0)
    df["is_purchase"] = np.where(df["event_type"] == "purchase", 1, 0)
    df["revenue"] = np.where(df["event_type"] == "purchase", df["price"], 0)

    first_event = df.groupby("user_id")["event_time"].min().reset_index()
    first_event.columns = ["user_id", "first_event_time"]

    df = df.merge(first_event, on="user_id", how="left")
    df["cohort_month"] = pd.to_datetime(df["first_event_time"]).dt.to_period("M").astype(str)

    df.to_csv(CLEANED_DATA_PATH, index=False)
    print("Feature engineering complete.")

if __name__ == "__main__":
    add_features()