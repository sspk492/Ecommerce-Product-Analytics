import pandas as pd
from config import (
    CLEANED_DATA_PATH,
    EVENT_SUMMARY_PATH,
    REVENUE_SUMMARY_PATH,
    CATEGORY_SUMMARY_PATH,
)

def generate_eda_summaries():
    df = pd.read_csv(CLEANED_DATA_PATH)

    event_summary = df["event_type"].value_counts().reset_index()
    event_summary.columns = ["event_type", "count"]
    event_summary.to_csv(EVENT_SUMMARY_PATH, index=False)

    revenue_summary = pd.DataFrame({
        "total_users": [df["user_id"].nunique()],
        "total_sessions": [df["user_session"].nunique()],
        "total_purchases": [(df["event_type"] == "purchase").sum()],
        "total_revenue": [df["price"].sum()]
    })
    revenue_summary.to_csv(REVENUE_SUMMARY_PATH, index=False)

    category_summary = (
        df[df["event_type"] == "purchase"]
        .groupby("category_code", as_index=False)
        .agg(
            purchases=("event_type", "count"),
            revenue=("price", "sum"),
            unique_users=("user_id", "nunique")
        )
        .sort_values("revenue", ascending=False)  # FIXED
    )

    category_summary.to_csv(CATEGORY_SUMMARY_PATH, index=False)

    print("EDA summary files created.")

if __name__ == "__main__":
    generate_eda_summaries()