"""
Test suite for Users API endpoints.
Demonstrates complex object validation and nested data testing.
"""
import pytest
from utils.test_data import UsersTestData
from config.config import config
from utils.models import User


class TestUsersAPI:
    """Test cases for Users API"""

    def test_get_all_users(self, api_client):
        """Test retrieving all users"""
        response = api_client.get(config.ENDPOINTS['users'])

        assert response.status_code == config.STATUS_OK
        users = response.json()
        assert isinstance(users, list), "Response should be a list"
        assert len(users) == 10, "Should return exactly 10 users"

    def test_get_single_user(self, api_client):
        """Test retrieving a specific user"""
        user_id = 1
        response = api_client.get(f"{config.ENDPOINTS['users']}/{user_id}")

        assert response.status_code == config.STATUS_OK
        user = api_client.validate_schema(response, User)
        assert user.id == user_id

    def test_all_users_schema_validation(self, api_client):
        """Test that every user, including the nested address/geo/company, matches the User schema"""
        response = api_client.get(config.ENDPOINTS['users'])

        assert response.status_code == config.STATUS_OK
        users = api_client.validate_list_schema(response, User)
        assert len(users) == 10
        for user in users:
            assert -90 <= float(user.address.geo.lat) <= 90, f"User {user.id} has an invalid latitude"
            assert -180 <= float(user.address.geo.lng) <= 180, f"User {user.id} has an invalid longitude"

    def test_user_email_format(self, api_client):
        """Test that all users have valid email format"""
        response = api_client.get(config.ENDPOINTS['users'])
        users = response.json()

        for user in users:
            email = user['email']
            assert '@' in email, f"Email {email} should contain @"
            assert '.' in email.split('@')[1], f"Email {email} should have valid domain"

    def test_create_user(self, api_client):
        """Test creating a new user"""
        response = api_client.post(
            config.ENDPOINTS['users'],
            json=UsersTestData.VALID_USER
        )

        assert response.status_code == config.STATUS_CREATED
        created_user = response.json()
        assert created_user['name'] == UsersTestData.VALID_USER['name']
        assert 'id' in created_user

    def test_get_user_posts(self, api_client):
        """Test retrieving posts for a specific user"""
        user_id = 1

        # Get user's posts using query parameter
        response = api_client.get(
            config.ENDPOINTS['posts'],
            params={'userId': user_id}
        )

        assert response.status_code == config.STATUS_OK
        posts = response.json()
        assert len(posts) > 0, f"User {user_id} should have posts"

        # Verify all posts belong to the user
        for post in posts:
            assert post['userId'] == user_id

    def test_performance_get_all_users(self, api_client):
        """Test that getting all users completes quickly"""
        response = api_client.get(config.ENDPOINTS['users'])

        assert response.status_code == config.STATUS_OK
        assert api_client.validate_response_time(response, max_time=1.5), \
            "Getting all users should complete in under 1.5 seconds"