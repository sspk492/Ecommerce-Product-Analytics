import pandas as pd
from config import CLEANED_DATA_PATH, FUNNEL_METRICS_PATH

def generate_funnel_metrics():

    df = pd.read_csv(CLEANED_DATA_PATH)

    # clean column names
    df.columns = df.columns.str.strip().str.lower()

    views = (df["event_type"] == "view").sum()
    carts = (df["event_type"] == "cart").sum()
    purchases = (df["event_type"] == "purchase").sum()

    funnel_metrics = pd.DataFrame({
        "metric": [
            "views",
            "carts",
            "purchases",
            "view_to_cart_rate",
            "cart_to_purchase_rate",
            "view_to_purchase_rate"
        ],
        "value": [
            views,
            carts,
            purchases,
            (carts / views * 100) if views else 0,
            (purchases / carts * 100) if carts else 0,
            (purchases / views * 100) if views else 0
        ]
    })

    funnel_metrics.to_csv(FUNNEL_METRICS_PATH, index=False)

    print("Funnel metrics created.")

if __name__ == "__main__":
    generate_funnel_metrics()