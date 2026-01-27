import pandas as pd
import os

# Define file paths
INPUT_FILE = "data/source_users.csv"
OUTPUT_FILE = "data/processed_users.json"


def run_etl_pipeline():
    """
    Reads the raw CSV, cleans the data, calculates bonuses,
    and saves the result as a JSON file.
    """
    print("🚀 Starting ETL Process...")

    # 1. EXTRACT (Read)
    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}. Run data_generator.py first!")

    # Read the CSV into a DataFrame
    df = pd.read_csv(INPUT_FILE)
    print(f"   Original count: {len(df)} rows")

    # 2. TRANSFORM (Clean & Calculate)

    # A. Filter: Keep only 'Active' users (removes 'Inactive' and NaNs/Nulls)
    # logic: "Give me rows where the 'status' column equals 'Active'"
    df_clean = df[df['status'] == 'Active'].copy()

    # B. Transformation: Calculate a 'bonus' column (10% of salary)
    # Note: No loop! This is vectorization.
    df_clean['bonus'] = df_clean['salary'] * 0.10

    # C. Formatting: Round bonus to 2 decimal places
    df_clean['bonus'] = df_clean['bonus'].round(2)

    print(f"   Cleaned count: {len(df_clean)} rows")

    # 3. LOAD (Write)
    # Save as JSON (Records format looks like a list of objects: [{...}, {...}])
    df_clean.to_json(OUTPUT_FILE, orient="records", indent=4)

    print(f"✅ ETL Finished! Data saved to {OUTPUT_FILE}")
    print(df_clean.head(3))


if __name__ == "__main__":
    run_etl_pipeline()