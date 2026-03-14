import pandas as pd
from config import CLEANED_DATA_PATH, COHORT_RETENTION_PATH

def build_cohort_retention():

    df = pd.read_csv(CLEANED_DATA_PATH)

    df.columns = df.columns.str.strip().str.lower()

    # convert event_time
    df["event_time"] = pd.to_datetime(df["event_time"])

    # create event_date from event_time
    df["event_date"] = df["event_time"].dt.date
    df["event_date"] = pd.to_datetime(df["event_date"])

    user_first_date = df.groupby("user_id", as_index=False)["event_date"].min()
    user_first_date.columns = ["user_id", "cohort_date"]

    df = df.merge(user_first_date, on="user_id", how="left")

    df["days_since_first"] = (df["event_date"] - df["cohort_date"]).dt.days

    cohort_data = (
        df.groupby(["cohort_date", "days_since_first"])["user_id"]
        .nunique()
        .reset_index(name="active_users")
    )

    cohort_sizes = (
        cohort_data[cohort_data["days_since_first"] == 0][["cohort_date", "active_users"]]
        .rename(columns={"active_users": "cohort_size"})
    )

    cohort_data = cohort_data.merge(cohort_sizes, on="cohort_date", how="left")

    cohort_data["retention_rate"] = cohort_data["active_users"] / cohort_data["cohort_size"]

    cohort_pivot = cohort_data.pivot(
        index="cohort_date",
        columns="days_since_first",
        values="retention_rate"
    )

    cohort_pivot.to_csv(COHORT_RETENTION_PATH)

    print("Cohort retention table created.")

if __name__ == "__main__":
    build_cohort_retention()