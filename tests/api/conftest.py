import pytest

from utils.api_client import APIClient


@pytest.fixture(scope="session")
def api_client():
    """One API client (and HTTP session) shared by every API test in the run."""
    with APIClient() as client:
        yield client
