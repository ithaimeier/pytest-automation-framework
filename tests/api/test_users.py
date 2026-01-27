"""
Test suite for Users API endpoints.
Demonstrates complex object validation and nested data testing.
"""
import pytest
from utils.api_client import APIClient
from utils.test_data import UsersTestData
from config.config import config


class TestUsersAPI:
    """Test cases for Users API"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test client before each test"""
        self.client = APIClient()
        yield
        self.client.close()

    def test_get_all_users(self):
        """Test retrieving all users"""
        response = self.client.get(config.ENDPOINTS['users'])

        assert response.status_code == config.STATUS_OK
        users = response.json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) == 10, "Should return exactly 10 users"

    def test_get_single_user(self):
        """Test retrieving a specific user"""
        user_id = 1
        response = self.client.get(f"{config.ENDPOINTS['users']}/{user_id}")

        assert response.status_code == config.STATUS_OK
        user = response.json()

        # Validate required fields exist
        for field in UsersTestData.REQUIRED_USER_FIELDS:
            assert field in user, f"User should have '{field}' field"

    def test_user_nested_address_structure(self):
        """Test that user has properly structured nested address"""
        response = self.client.get(f"{config.ENDPOINTS['users']}/1")
        user = response.json()

        assert 'address' in user, "User should have address object"
        address = user['address']

        required_address_fields = ['street', 'suite', 'city', 'zipcode', 'geo']
        for field in required_address_fields:
            assert field in address, f"Address should have '{field}' field"

        # Validate geo coordinates
        assert 'lat' in address['geo'], "Geo should have latitude"
        assert 'lng' in address['geo'], "Geo should have longitude"

    def test_user_email_format(self):
        """Test that all users have valid email format"""
        response = self.client.get(config.ENDPOINTS['users'])
        users = response.json()

        for user in users:
            email = user['email']
            assert '@' in email, f"Email {email} should contain @"
            assert '.' in email.split('@')[1], f"Email {email} should have valid domain"

    def test_create_user(self):
        """Test creating a new user"""
        response = self.client.post(
            config.ENDPOINTS['users'],
            json=UsersTestData.VALID_USER
        )

        assert response.status_code == config.STATUS_CREATED
        created_user = response.json()
        assert created_user['name'] == UsersTestData.VALID_USER['name']
        assert 'id' in created_user

    def test_get_user_posts(self):
        """Test retrieving posts for a specific user"""
        user_id = 1

        # Get user's posts using query parameter
        response = self.client.get(
            config.ENDPOINTS['posts'],
            params={'userId': user_id}
        )

        assert response.status_code == config.STATUS_OK
        posts = response.json()
        assert len(posts) > 0, f"User {user_id} should have posts"

        # Verify all posts belong to the user
        for post in posts:
            assert post['userId'] == user_id

    def test_performance_get_all_users(self):
        """Test that getting all users completes quickly"""
        response = self.client.get(config.ENDPOINTS['users'])

        assert response.status_code == config.STATUS_OK
        assert self.client.validate_response_time(response, max_time=1.5), \
            "Getting all users should complete in under 1.5 seconds"