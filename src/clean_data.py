import numpy as np
import pandas as pd
from config import SAMPLE_DATA_PATH, CLEANED_DATA_PATH

def clean_dataset():
    df = pd.read_csv(SAMPLE_DATA_PATH)

    print("Before cleaning:", df.shape)

    df = df.drop_duplicates()

    df["event_time"] = pd.to_datetime(df["event_time"], errors="coerce")

    text_cols = ["event_type", "category_code", "brand", "user_session"]
    for col in text_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.lower()

    df["category_code"] = df["category_code"].replace("nan", np.nan).fillna("unknown")
    df["brand"] = df["brand"].replace("nan", np.nan).fillna("unknown")

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df[df["price"].notna()]
    df = df[df["price"] >= 0]

    df = df[df["event_time"].notna()]
    df = df[df["user_id"].notna()]
    df = df[df["user_session"].notna()]

    print("After cleaning:", df.shape)

    df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"Cleaned data saved to: {CLEANED_DATA_PATH}")

if __name__ == "__main__":
    clean_dataset()