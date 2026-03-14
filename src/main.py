from sample_data import create_sample
from clean_data import clean_dataset
from feature_engineering import add_features
from eda_summary import generate_eda_summaries
from funnel_analysis import generate_funnel_metrics
from user_segmentation import build_user_metrics
from cohort_retention import build_cohort_retention

def run_pipeline():
    print("Step 1: Creating sample...")
    create_sample()

    print("Step 2: Cleaning data...")
    clean_dataset()

    print("Step 3: Adding features...")
    add_features()

    print("Step 4: Generating EDA summaries...")
    generate_eda_summaries()

    print("Step 5: Generating funnel metrics...")
    generate_funnel_metrics()

    print("Step 6: Building user metrics...")
    build_user_metrics()

    print("Step 7: Building cohort retention...")
    build_cohort_retention()

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()