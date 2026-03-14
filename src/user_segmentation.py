import numpy as np
import pandas as pd
from config import CLEANED_DATA_PATH, USER_METRICS_PATH

def build_user_metrics():

    df = pd.read_csv(CLEANED_DATA_PATH)

    # clean column names
    df.columns = df.columns.str.strip().str.lower()

    df["event_time"] = pd.to_datetime(df["event_time"])

    # create event indicator columns if they don't exist
    if "is_view" not in df.columns:
        df["is_view"] = (df["event_type"] == "view").astype(int)

    if "is_cart" not in df.columns:
        df["is_cart"] = (df["event_type"] == "cart").astype(int)

    if "is_purchase" not in df.columns:
        df["is_purchase"] = (df["event_type"] == "purchase").astype(int)

    user_metrics = (
        df.groupby("user_id", as_index=False)
        .agg(
            first_event_time=("event_time", "min"),
            last_event_time=("event_time", "max"),
            total_events=("event_type", "count"),
            total_sessions=("user_session", "nunique"),
            total_views=("is_view", "sum"),
            total_carts=("is_cart", "sum"),
            total_purchases=("is_purchase", "sum"),
            total_revenue=("price", "sum")   # using price
        )
    )

    user_metrics["active_days"] = (
        user_metrics["last_event_time"] - user_metrics["first_event_time"]
    ).dt.days

    user_metrics["converted"] = (user_metrics["total_purchases"] > 0).astype(int)

    user_metrics["avg_revenue_per_purchase"] = np.where(
        user_metrics["total_purchases"] > 0,
        user_metrics["total_revenue"] / user_metrics["total_purchases"],
        0
    )

    user_metrics.to_csv(USER_METRICS_PATH, index=False)

    print("User metrics created.")

if __name__ == "__main__":
    build_user_metrics()