import pandas as pd
from config import RAW_DATA_PATH, SAMPLE_DATA_PATH, SAMPLE_SIZE, RANDOM_STATE

def create_sample():
    print("Reading raw dataset...")
    df = pd.read_csv(RAW_DATA_PATH)

    print(f"Raw shape: {df.shape}")
    df_sample = df.sample(n=SAMPLE_SIZE, random_state=RANDOM_STATE)

    df_sample.to_csv(SAMPLE_DATA_PATH, index=False)
    print(f"Sample saved to: {SAMPLE_DATA_PATH}")
    print(f"Sample shape: {df_sample.shape}")

if __name__ == "__main__":
    create_sample()