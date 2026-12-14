"""
Test configuration. Values that differ between environments are read from
environment variables, with defaults that target the public JSONPlaceholder API.

    BASE_URL          API and site under test (default: https://jsonplaceholder.typicode.com)
    REQUEST_TIMEOUT   HTTP request timeout in seconds (default: 10)
"""
import os
from typing import ClassVar


class Config:
    """Configuration for the API and UI suites."""

    BASE_URL = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
    DEFAULT_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT", "10"))

    ENDPOINTS: ClassVar[dict[str, str]] = {
        "posts": "/posts",
        "users": "/users",
        "comments": "/comments",
        "albums": "/albums",
        "photos": "/photos",
    }

    STATUS_OK = 200
    STATUS_CREATED = 201
    STATUS_NOT_FOUND = 404

    @classmethod
    def get_endpoint_url(cls, endpoint: str) -> str:
        """Get the full URL for a named endpoint."""
        return f"{cls.BASE_URL}{cls.ENDPOINTS.get(endpoint, '')}"


config = Config()
