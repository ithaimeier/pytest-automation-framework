"""
Test suite for Comments API endpoints.
Demonstrates relationship testing and data validation.
"""
import pytest

from config.config import config
from utils.models import Comment
from utils.test_data import CommentsTestData


class TestCommentsAPI:
    """Test cases for Comments API"""

    def test_get_all_comments(self, api_client):
        """Test retrieving all comments"""
        response = api_client.get(config.ENDPOINTS['comments'])

        assert response.status_code == config.STATUS_OK
        comments = response.json()
        assert isinstance(comments, list)
        assert len(comments) > 0

    def test_get_comments_for_post(self, api_client):
        """Test retrieving comments for a specific post"""
        post_id = 1
        response = api_client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert response.status_code == config.STATUS_OK
        comments = response.json()

        # Verify all comments belong to the post
        for comment in comments:
            assert comment['postId'] == post_id, \
                f"Comment should belong to post {post_id}"

    def test_comment_schema_validation(self, api_client):
        """Test that a single comment matches the Comment schema"""
        response = api_client.get(f"{config.ENDPOINTS['comments']}/1")

        assert response.status_code == config.STATUS_OK
        comment = api_client.validate_schema(response, Comment)
        assert comment.id == 1

    def test_post_comments_schema_validation(self, api_client):
        """Test that every comment of a post matches the Comment schema"""
        response = api_client.get(config.ENDPOINTS['comments'], params={'postId': 1})

        assert response.status_code == config.STATUS_OK
        comments = api_client.validate_list_schema(response, Comment)
        assert comments, "Post 1 should have comments"

    def test_create_comment(self, api_client):
        """Test creating a new comment"""
        response = api_client.post(
            config.ENDPOINTS['comments'],
            json=CommentsTestData.VALID_COMMENT
        )

        assert response.status_code == config.STATUS_CREATED
        created_comment = response.json()
        assert created_comment['email'] == CommentsTestData.VALID_COMMENT['email']
        assert 'id' in created_comment

    def test_post_has_comments(self, api_client):
        """Test verifying relationship between posts and comments"""
        post_id = 1

        # First, verify post exists
        post_response = api_client.get(f"{config.ENDPOINTS['posts']}/{post_id}")
        assert post_response.status_code == config.STATUS_OK

        # Then get its comments
        comments_response = api_client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert comments_response.status_code == config.STATUS_OK
        comments = comments_response.json()
        assert len(comments) > 0, f"Post {post_id} should have comments"

    @pytest.mark.parametrize("post_id", [1, 2, 3])
    def test_multiple_posts_have_comments(self, api_client, post_id):
        """Test that multiple posts have associated comments"""
        response = api_client.get(
            config.ENDPOINTS['comments'],
            params={'postId': post_id}
        )

        assert response.status_code == config.STATUS_OK
        comments = response.json()
        assert len(comments) > 0, f"Post {post_id} should have comments"