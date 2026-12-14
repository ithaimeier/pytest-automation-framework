from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
INPUT_FILE = DATA_DIR / "source_users.csv"
OUTPUT_FILE = DATA_DIR / "processed_users.json"

REQUIRED_COLUMNS = ("user_id", "department", "salary", "status")
BONUS_RATE = 0.10


def run_etl_pipeline(input_file: Path | str = INPUT_FILE, output_file: Path | str = OUTPUT_FILE) -> pd.DataFrame:
    """
    Read the users CSV, keep only 'Active' users, add a 10% 'bonus' column
    and write the result as a JSON list of records.

    A CSV with a header but no rows, or with no active users, produces an
    empty JSON list. A CSV missing any of REQUIRED_COLUMNS raises ValueError.

    Returns the transformed DataFrame.
    """
    input_file = Path(input_file)
    output_file = Path(output_file)

    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_file}. Run src/data_generator.py first.")

    df = pd.read_csv(input_file)

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Input file {input_file} is missing required columns: {', '.join(missing)}")

    # Rows whose status is 'Inactive' or empty (NaN) are dropped.
    active = df[df["status"] == "Active"].copy()
    active["bonus"] = (active["salary"] * BONUS_RATE).round(2)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    active.to_json(output_file, orient="records", indent=4)

    print(f"ETL: {len(df)} rows read, {len(active)} active rows written to {output_file}")
    return active


if __name__ == "__main__":
    run_etl_pipeline()
