"""
API Client module providing reusable methods for API interactions.
This promotes DRY principles and makes tests cleaner.
"""
import requests
from typing import Dict, Optional, Any
from config.config import config


class APIClient:
    """
    Base API client with common HTTP methods.
    Handles requests and provides a clean interface for tests.
    """

    def __init__(self, base_url: str = None):
        self.base_url = base_url or config.BASE_URL
        self.session = requests.Session()
        self.timeout = config.DEFAULT_TIMEOUT

    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """
        Perform GET request

        Args:
            endpoint: API endpoint path
            params: Optional query parameters

        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params, timeout=self.timeout)
        return response

    def post(self, endpoint: str, data: Optional[Dict] = None,
             json: Optional[Dict] = None) -> requests.Response:
        """
        Perform POST request

        Args:
            endpoint: API endpoint path
            data: Optional form data
            json: Optional JSON payload

        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, data=data, json=json, timeout=self.timeout)
        return response

    def put(self, endpoint: str, data: Optional[Dict] = None,
            json: Optional[Dict] = None) -> requests.Response:
        """
        Perform PUT request

        Args:
            endpoint: API endpoint path
            data: Optional form data
            json: Optional JSON payload

        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, data=data, json=json, timeout=self.timeout)
        return response

    def delete(self, endpoint: str) -> requests.Response:
        """
        Perform DELETE request

        Args:
            endpoint: API endpoint path

        Returns:
            Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url, timeout=self.timeout)
        return response

    def validate_status_code(self, response: requests.Response,
                             expected_status: int) -> bool:
        """
        Validate response status code

        Args:
            response: Response object
            expected_status: Expected HTTP status code

        Returns:
            True if status matches, False otherwise
        """
        return response.status_code == expected_status

    def validate_response_time(self, response: requests.Response,
                               max_time: float = 2.0) -> bool:
        """
        Validate response time is within acceptable range

        Args:
            response: Response object
            max_time: Maximum acceptable response time in seconds

        Returns:
            True if response time is acceptable, False otherwise
        """
        return response.elapsed.total_seconds() < max_time

    def close(self):
        """Close the session"""
        self.session.close()