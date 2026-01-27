"""
Test suite for Posts API endpoints.
Demonstrates CRUD operations testing and validation strategies.
"""
import pytest
from utils.api_client import APIClient
from utils.test_data import PostsTestData
from config.config import config


class TestPostsAPI:
    """Test cases for Posts API"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test client before each test"""
        self.client = APIClient()
        yield
        self.client.close()

    def test_get_all_posts(self):
        """Test retrieving all posts"""
        response = self.client.get(config.ENDPOINTS['posts'])

        assert response.status_code == config.STATUS_OK, "Status code should be 200"
        assert isinstance(response.json(), list), "Response should be a list"
        assert len(response.json()) > 0, "Should return at least one post"
        assert self.client.validate_response_time(response), "Response time should be under 2s"

    def test_get_single_post(self):
        """Test retrieving a specific post by ID"""
        post_id = 1
        response = self.client.get(f"{config.ENDPOINTS['posts']}/{post_id}")

        assert response.status_code == config.STATUS_OK
        post = response.json()
        assert post['id'] == post_id, f"Post ID should be {post_id}"
        assert 'userId' in post, "Post should have userId field"
        assert 'title' in post, "Post should have title field"
        assert 'body' in post, "Post should have body field"

    def test_get_nonexistent_post(self):
        """Test retrieving a post that doesn't exist"""
        response = self.client.get(f"{config.ENDPOINTS['posts']}/99999")

        # JSONPlaceholder returns 404 for non-existent resources
        assert response.status_code == config.STATUS_NOT_FOUND

    def test_create_post(self):
        """Test creating a new post"""
        response = self.client.post(
            config.ENDPOINTS['posts'],
            json=PostsTestData.VALID_POST
        )

        assert response.status_code == config.STATUS_CREATED, "Status should be 201 for created resource"
        created_post = response.json()
        assert created_post['title'] == PostsTestData.VALID_POST['title']
        assert created_post['body'] == PostsTestData.VALID_POST['body']
        assert 'id' in created_post, "Created post should have an ID"

    def test_update_post(self):
        """Test updating an existing post"""
        post_id = 1
        response = self.client.put(
            f"{config.ENDPOINTS['posts']}/{post_id}",
            json=PostsTestData.UPDATED_POST
        )

        assert response.status_code == config.STATUS_OK
        updated_post = response.json()
        assert updated_post['title'] == PostsTestData.UPDATED_POST['title']
        assert updated_post['id'] == post_id

    def test_delete_post(self):
        """Test deleting a post"""
        post_id = 1
        response = self.client.delete(f"{config.ENDPOINTS['posts']}/{post_id}")

        assert response.status_code == config.STATUS_OK

    @pytest.mark.parametrize("post_id", [1, 2, 3, 5, 10])
    def test_get_multiple_posts(self, post_id):
        """Test retrieving multiple posts using parameterization"""
        response = self.client.get(f"{config.ENDPOINTS['posts']}/{post_id}")

        assert response.status_code == config.STATUS_OK
        post = response.json()
        assert post['id'] == post_id

    def test_filter_posts_by_user(self):
        """Test filtering posts by userId"""
        user_id = 1
        response = self.client.get(
            config.ENDPOINTS['posts'],
            params={'userId': user_id}
        )

        assert response.status_code == config.STATUS_OK
        posts = response.json()
        assert len(posts) > 0, "Should return posts for the user"

        # Verify all posts belong to the specified user
        for post in posts:
            assert post['userId'] == user_id, f"All posts should belong to user {user_id}"

    def test_post_schema_validation(self):
        """Test that post response has correct schema"""
        response = self.client.get(f"{config.ENDPOINTS['posts']}/1")
        post = response.json()

        required_fields = ['userId', 'id', 'title', 'body']
        for field in required_fields:
            assert field in post, f"Post should have '{field}' field"

        # Type validation
        assert isinstance(post['userId'], int), "userId should be integer"
        assert isinstance(post['id'], int), "id should be integer"
        assert isinstance(post['title'], str), "title should be string"
        assert isinstance(post['body'], str), "body should be string"