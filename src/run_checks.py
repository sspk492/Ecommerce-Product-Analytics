import pandas as pd
from config import CLEANED_DATA_PATH

def run_basic_checks():
    df = pd.read_csv(CLEANED_DATA_PATH)

    print("=== BASIC DATA CHECKS ===")
    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    print("\n=== EVENT TYPES ===")
    print(df["event_type"].value_counts(dropna=False))

    print("\n=== MISSING VALUES ===")
    print(df.isnull().sum())

    print("\n=== PRICE SUMMARY ===")
    print(df["price"].describe())

    print("\n=== UNIQUE USERS ===")
    print(df["user_id"].nunique())

    print("\n=== UNIQUE SESSIONS ===")
    print(df["user_session"].nunique())

if __name__ == "__main__":
    run_basic_checks()