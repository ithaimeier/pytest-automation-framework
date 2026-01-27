import pytest
import pandas as pd
import os
from src.etl_process import run_etl_pipeline, INPUT_FILE, OUTPUT_FILE


# --- THE SETUP (Fixture) ---
@pytest.fixture
def setup_test_data():
    """
    Creates a controlled CSV file before the test runs.
    This ensures we aren't testing against random data.
    """
    # 1. Define specific scenarios (Active vs Inactive)
    data = [
        {"user_id": 101, "department": "Sales", "salary": 1000, "status": "Active"},
        {"user_id": 102, "department": "HR", "salary": 2000, "status": "Inactive"},  # Should be removed
        {"user_id": 103, "department": "Eng", "salary": 5000, "status": "Active"}
    ]

    # 2. Save as CSV (mocking the 'Extract' phase)
    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(INPUT_FILE), exist_ok=True)
    df.to_csv(INPUT_FILE, index=False)

    print("\n[Fixture] Created temporary test CSV.")

    # 3. Pass control to the test function
    yield

    # 4. Teardown (Optional: Clean up after test)
    # if os.path.exists(INPUT_FILE):
    #     os.remove(INPUT_FILE)
    print("[Fixture] Test finished.")


# --- THE TEST ---
def test_etl_removes_inactive_users_and_calculates_bonus(setup_test_data):
    """
    Verifies the ETL pipeline logic.
    Argument 'setup_test_data' tells pytest to run the fixture above first.
    """
    # 1. ACT (Run the application)
    run_etl_pipeline()

    # 2. ASSERT (Verify results)
    assert os.path.exists(OUTPUT_FILE), "Output JSON file was not created!"

    # Load the result back into Pandas to check it
    df_result = pd.read_json(OUTPUT_FILE)

    # Check 1: Did we filter out the 'Inactive' user?
    # We started with 3 rows, 1 was inactive. Should have 2 left.
    assert len(df_result) == 2, f"Expected 2 rows, but found {len(df_result)}"

    # Check 2: Verify the logic (Bonus = 10% of Salary)
    # Let's check User 101 (Salary 1000 -> Bonus should be 100)

    # Filter to find user 101
    user_101 = df_result[df_result['user_id'] == 101].iloc[0]

    assert user_101['bonus'] == 100.0, f"Bonus calculation failed! Got {user_101['bonus']}"

    print("\n✅ Test Passed: Logic validated!")