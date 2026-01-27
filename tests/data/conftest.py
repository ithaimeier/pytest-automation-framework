# tests/conftest.py
import pytest
import pandas as pd
import os
from src.etl_process import INPUT_FILE


@pytest.fixture
def setup_test_data():
    """
    Infrastructure: Creates a controlled CSV file before tests run.
    Scope: This can be shared across multiple test files.
    """
    print("\n[Infra] Setting up test data...")

    # 1. Define specific scenarios
    data = [
        {"user_id": 101, "department": "Sales", "salary": 1000, "status": "Active"},
        {"user_id": 102, "department": "HR", "salary": 2000, "status": "Inactive"},
        {"user_id": 103, "department": "Eng", "salary": 5000, "status": "Active"}
    ]

    # 2. Save as CSV
    os.makedirs(os.path.dirname(INPUT_FILE), exist_ok=True)
    df = pd.DataFrame(data)
    df.to_csv(INPUT_FILE, index=False)

    # 3. Yield control to the test
    yield

    # 4. Teardown (Optional cleaning)
    # print("[Infra] Tearing down...")
    # if os.path.exists(INPUT_FILE):
    #    os.remove(INPUT_FILE)