from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "2020-Jan.csv"
SAMPLE_DATA_PATH = BASE_DIR / "data" / "sample" / "ecommerce_sample.csv"
CLEANED_DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_events.csv"

TABLES_DIR = BASE_DIR / "outputs" / "tables"
CHARTS_DIR = BASE_DIR / "outputs" / "charts"

EVENT_SUMMARY_PATH = TABLES_DIR / "event_summary.csv"
REVENUE_SUMMARY_PATH = TABLES_DIR / "revenue_summary.csv"
CATEGORY_SUMMARY_PATH = TABLES_DIR / "category_summary.csv"
FUNNEL_METRICS_PATH = TABLES_DIR / "funnel_metrics.csv"
USER_METRICS_PATH = TABLES_DIR / "user_metrics.csv"
COHORT_RETENTION_PATH = TABLES_DIR / "cohort_retention.csv"

SAMPLE_SIZE = 400_000
RANDOM_STATE = 42

for path in [
    BASE_DIR / "data" / "sample",
    BASE_DIR / "data" / "processed",
    TABLES_DIR,
    CHARTS_DIR,
]:
    path.mkdir(parents=True, exist_ok=True)