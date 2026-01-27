"""
Test suite for Comments API endpoints.
Demonstrates relationship testing and data validation.
"""
import pytest
from utils.api_client import APIClient
from utils.test_data import CommentsTestData
from config.config import config


class TestCommentsAPI:
    """Test cases for Comments API"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test client before each test"""
        self.client = APIClient()
        yield
        self.client.close()

    def test_get_all_comments(self):
        """Test retrieving all comments"""
        response = self.client.get(config.ENDPOINTS['comments'])

        assert response.status_code == config.STATUS_OK
        comments = response.json()
        assert isinstance(comments, list)
        assert len(comments) > 0

    def test_get_comments_for_post(self):
        """Test retrieving comments for a specific post"""
        post_id = 1
        response = self.client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert response.status_code == config.STATUS_OK
        comments = response.json()

        # Verify all comments belong to the post
        for comment in comments:
            assert comment['postId'] == post_id, \
                f"Comment should belong to post {post_id}"

    def test_comment_schema_validation(self):
        """Test that comments have correct schema"""
        response = self.client.get(f"{config.ENDPOINTS['comments']}/1")
        comment = response.json()

        for field in CommentsTestData.REQUIRED_COMMENT_FIELDS:
            assert field in comment, f"Comment should have '{field}' field"

        # Type validation
        assert isinstance(comment['postId'], int)
        assert isinstance(comment['id'], int)
        assert isinstance(comment['name'], str)
        assert isinstance(comment['email'], str)
        assert isinstance(comment['body'], str)

    def test_create_comment(self):
        """Test creating a new comment"""
        response = self.client.post(
            config.ENDPOINTS['comments'],
            json=CommentsTestData.VALID_COMMENT
        )

        assert response.status_code == config.STATUS_CREATED
        created_comment = response.json()
        assert created_comment['email'] == CommentsTestData.VALID_COMMENT['email']
        assert 'id' in created_comment

    def test_post_has_comments(self):
        """Test verifying relationship between posts and comments"""
        post_id = 1

        # First, verify post exists
        post_response = self.client.get(f"{config.ENDPOINTS['posts']}/{post_id}")
        assert post_response.status_code == config.STATUS_OK

        # Then get its comments
        comments_response = self.client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert comments_response.status_code == config.STATUS_OK
        comments = comments_response.json()
        assert len(comments) > 0, f"Post {post_id} should have comments"

    @pytest.mark.parametrize("post_id", [1, 2, 3])
    def test_multiple_posts_have_comments(self, post_id):
        """Test that multiple posts have associated comments"""
        response = self.client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert response.status_code == config.STATUS_OK
        comments = response.json()
        assert len(comments) > 0, f"Post {post_id} should have comments"