from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture
def write_csv(tmp_path: Path):
    """Return a helper that writes rows (list of dicts) to a CSV under tmp_path and returns its path."""

    def _write(rows, columns=("user_id", "department", "salary", "status"), name="source_users.csv") -> Path:
        path = tmp_path / name
        pd.DataFrame(rows, columns=list(columns)).to_csv(path, index=False)
        return path

    return _write


@pytest.fixture
def output_file(tmp_path: Path) -> Path:
    return tmp_path / "processed_users.json"
