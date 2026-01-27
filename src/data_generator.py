import pandas as pd
import random
import os
from typing import List

# Define the path where we want to save our data
OUTPUT_PATH = "data/source_users.csv"


def generate_user_data(num_rows: int = 100) -> None:
    """
    Generates a sample CSV file with user data.
    Simulates an 'Extract' from a production DB.
    """

    print(f"Generating {num_rows} rows of data...")

    # 1. Create lists of data (Python List Comprehensions)
    ids = range(1001, 1001 + num_rows)

    # Randomly assign departments
    departments = ["Sales", "Engineering", "HR", "Marketing"]
    dept_column = [random.choice(departments) for _ in range(num_rows)]

    # Randomly assign salary (integers)
    salary_column = [random.randint(50000, 150000) for _ in range(num_rows)]

    # Randomly assign status (with some edge cases for testing later!)
    # 90% active, 10% null/empty to simulate bad data
    statuses = ["Active", "Inactive", None]
    status_column = [random.choices(statuses, weights=[0.8, 0.1, 0.1])[0] for _ in range(num_rows)]

    # 2. Create a Pandas DataFrame (Think of this as an Excel sheet in memory)
    df = pd.DataFrame({
        "user_id": ids,
        "department": dept_column,
        "salary": salary_column,
        "status": status_column
    })

    # 3. Save to CSV
    # Ensure the 'data' directory exists, if not create it
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"✅ Success! File saved to: {OUTPUT_PATH}")
    print(f"Preview:\n{df.head()}")  # Print the first 5 rows


# This block ensures the script runs only when executed directly
if __name__ == "__main__":
    generate_user_data(50)