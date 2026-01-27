"""
Configuration module for the API automation framework.
Centralized configuration management for different environments.
"""
import os
from typing import Dict


class Config:
    """Base configuration class"""

    # API Base URLs
    BASE_URL = "https://jsonplaceholder.typicode.com"

    # Timeouts
    DEFAULT_TIMEOUT = 10

    # Endpoints
    ENDPOINTS = {
        'posts': '/posts',
        'users': '/users',
        'comments': '/comments',
        'albums': '/albums',
        'photos': '/photos'
    }

    # Expected status codes
    STATUS_OK = 200
    STATUS_CREATED = 201
    STATUS_NOT_FOUND = 404

    @classmethod
    def get_endpoint_url(cls, endpoint: str) -> str:
        """Get full URL for an endpoint"""
        return f"{cls.BASE_URL}{cls.ENDPOINTS.get(endpoint, '')}"


class TestConfig(Config):
    """Test environment configuration"""
    DEBUG = True


class ProdConfig(Config):
    """Production environment configuration"""
    DEBUG = False


# Default to test config
config = TestConfig()