import json

import pytest

from src.etl_process import run_etl_pipeline


def read_output(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def test_etl_keeps_active_users_and_calculates_bonus(write_csv, output_file):
    source = write_csv([
        {"user_id": 101, "department": "Sales", "salary": 1000, "status": "Active"},
        {"user_id": 102, "department": "HR", "salary": 2000, "status": "Inactive"},
        {"user_id": 103, "department": "Eng", "salary": 5000, "status": "Active"},
        {"user_id": 104, "department": "Eng", "salary": 3000, "status": None},
    ])

    run_etl_pipeline(source, output_file)

    result = read_output(output_file)
    assert [row["user_id"] for row in result] == [101, 103], "Inactive and empty-status users should be dropped"
    assert {row["user_id"]: row["bonus"] for row in result} == {101: 100.0, 103: 500.0}


def test_etl_rounds_bonus_to_two_decimals(write_csv, output_file):
    source = write_csv([{"user_id": 1, "department": "Sales", "salary": 12345.678, "status": "Active"}])

    run_etl_pipeline(source, output_file)

    assert read_output(output_file)[0]["bonus"] == 1234.57


def test_etl_with_header_only_input_writes_empty_list(write_csv, output_file):
    source = write_csv([])

    run_etl_pipeline(source, output_file)

    assert read_output(output_file) == []


def test_etl_with_no_active_users_writes_empty_list(write_csv, output_file):
    source = write_csv([
        {"user_id": 1, "department": "HR", "salary": 1000, "status": "Inactive"},
        {"user_id": 2, "department": "HR", "salary": 2000, "status": None},
    ])

    run_etl_pipeline(source, output_file)

    assert read_output(output_file) == []


def test_etl_missing_column_raises_clear_error(write_csv, output_file):
    source = write_csv(
        [{"user_id": 1, "department": "HR", "status": "Active"}],
        columns=("user_id", "department", "status"),
    )

    with pytest.raises(ValueError, match="missing required columns: salary"):
        run_etl_pipeline(source, output_file)

    assert not output_file.exists()


def test_etl_missing_input_file_raises(tmp_path, output_file):
    with pytest.raises(FileNotFoundError):
        run_etl_pipeline(tmp_path / "does_not_exist.csv", output_file)
