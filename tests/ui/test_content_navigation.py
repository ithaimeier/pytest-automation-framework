"""
UI tests for content validation on JSONPlaceholder website.
Validates displayed content against expected baseline data.
"""
import json
import pytest
from playwright.sync_api import Page
from pages.home_page import HomePage
from utils.file_helper import FileHelper


class TestContentValidation:
    """Test cases for validating displayed content"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Setup before each test"""
        self.page = page
        self.home_page = HomePage(page)
        self.home_page.navigate()
        self.file_helper = FileHelper()

    def test_posts_content_matches_expected(self):
        """Test that displayed posts match expected content"""
        # Navigate to posts
        self.home_page.click_posts_link()
        self.home_page.wait_for_json_content()

        # Get displayed content
        displayed_content = self.home_page.get_json_content()
        displayed_posts = json.loads(displayed_content)

        # Get expected content
        expected_posts = self.file_helper.read_expected_content('posts')

        # Validate first 3 posts match expected
        for i, expected_post in enumerate(expected_posts):
            displayed_post = displayed_posts[i]

            assert displayed_post['id'] == expected_post['id'], \
                f"Post {i + 1} ID should match"
            assert displayed_post['userId'] == expected_post['userId'], \
                f"Post {i + 1} userId should match"
            assert displayed_post['title'] == expected_post['title'], \
                f"Post {i + 1} title should match"
            assert displayed_post['body'] == expected_post['body'], \
                f"Post {i + 1} body should match"

    def test_comments_content_matches_expected(self):
        """Test that displayed comments match expected content"""
        self.home_page.click_comments_link()
        self.home_page.wait_for_json_content()

        displayed_content = self.home_page.get_json_content()
        displayed_comments = json.loads(displayed_content)

        expected_comments = self.file_helper.read_expected_content('comments')

        # Validate first 3 comments
        for i, expected_comment in enumerate(expected_comments):
            displayed_comment = displayed_comments[i]

            assert displayed_comment['postId'] == expected_comment['postId'], \
                f"Comment {i + 1} postId should match"
            assert displayed_comment['id'] == expected_comment['id'], \
                f"Comment {i + 1} ID should match"
            assert displayed_comment['name'] == expected_comment['name'], \
                f"Comment {i + 1} name should match"
            assert displayed_comment['email'] == expected_comment['email'], \
                f"Comment {i + 1} email should match"
            assert displayed_comment['body'] == expected_comment['body'], \
                f"Comment {i + 1} body should match"

    def test_albums_content_matches_expected(self):
        """Test that displayed albums match expected content"""
        self.home_page.click_albums_link()
        self.home_page.wait_for_json_content()

        displayed_content = self.home_page.get_json_content()
        displayed_albums = json.loads(displayed_content)

        expected_albums = self.file_helper.read_expected_content('albums')

        # Validate first 3 albums
        for i, expected_album in enumerate(expected_albums):
            displayed_album = displayed_albums[i]

            assert displayed_album['userId'] == expected_album['userId'], \
                f"Album {i + 1} userId should match"
            assert displayed_album['id'] == expected_album['id'], \
                f"Album {i + 1} ID should match"
            assert displayed_album['title'] == expected_album['title'], \
                f"Album {i + 1} title should match"

    def test_posts_structure_validation(self):
        """Test that all posts have required structure"""
        self.home_page.click_posts_link()
        self.home_page.wait_for_json_content()

        displayed_content = self.home_page.get_json_content()
        displayed_posts = json.loads(displayed_content)

        required_fields = ['userId', 'id', 'title', 'body']

        # Check first 10 posts for required fields
        for i, post in enumerate(displayed_posts[:10]):
            for field in required_fields:
                assert field in post, \
                    f"Post {i + 1} should have '{field}' field"

            # Type validation
            assert isinstance(post['userId'], int), \
                f"Post {i + 1} userId should be integer"
            assert isinstance(post['id'], int), \
                f"Post {i + 1} id should be integer"
            assert isinstance(post['title'], str), \
                f"Post {i + 1} title should be string"
            assert isinstance(post['body'], str), \
                f"Post {i + 1} body should be string"

    def test_total_counts(self):
        """Test that resource counts are as expected"""
        # Test posts count
        self.home_page.click_posts_link()
        self.home_page.wait_for_json_content()
        displayed_posts = json.loads(self.home_page.get_json_content())
        assert len(displayed_posts) == 100, "Should have exactly 100 posts"

        # Navigate back and test comments count
        self.home_page.navigate()
        self.home_page.click_comments_link()
        self.home_page.wait_for_json_content()
        displayed_comments = json.loads(self.home_page.get_json_content())
        assert len(displayed_comments) == 500, "Should have exactly 500 comments"

        # Navigate back and test albums count
        self.home_page.navigate()
        self.home_page.click_albums_link()
        self.home_page.wait_for_json_content()
        displayed_albums = json.loads(self.home_page.get_json_content())
        assert len(displayed_albums) == 100, "Should have exactly 100 albums"

    @pytest.mark.parametrize("resource,expected_count", [
        ("posts", 100),
        ("comments", 500),
        ("albums", 100),
        ("todos", 200),
        ("users", 10),
    ])
    def test_resource_counts_parametrized(self, resource, expected_count):
        """Test resource counts using parameterization"""
        # Click the appropriate link
        link_method = f"click_{resource}_link"
        getattr(self.home_page, link_method)()

        self.home_page.wait_for_json_content()
        displayed_content = json.loads(self.home_page.get_json_content())

        assert len(displayed_content) == expected_count, \
            f"Should have exactly {expected_count} {resource}"