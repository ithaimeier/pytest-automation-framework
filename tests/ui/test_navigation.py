"""
UI tests for navigation on JSONPlaceholder website.
Tests clicking links and verifying navigation.
"""
import pytest
from playwright.sync_api import Page

from pages.home_page import HomePage


class TestNavigation:
    """Test cases for website navigation"""

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        """Setup before each test"""
        self.page = page
        self.home_page = HomePage(page)
        self.home_page.navigate()

    def test_navigate_to_posts(self):
        """Test clicking Posts link and verifying navigation"""
        self.home_page.click_posts_link()

        # Verify URL changed
        assert self.home_page.verify_url_contains("/posts"), \
            "URL should contain /posts"

        # Verify JSON content is loaded
        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert len(content) > 0, "Posts content should be loaded"
        assert '"userId"' in content, "Posts should contain userId field"
        assert '"title"' in content, "Posts should contain title field"

    def test_navigate_to_comments(self):
        """Test clicking Comments link and verifying navigation"""
        self.home_page.click_comments_link()

        assert self.home_page.verify_url_contains("/comments"), \
            "URL should contain /comments"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert '"postId"' in content, "Comments should contain postId field"
        assert '"email"' in content, "Comments should contain email field"

    def test_navigate_to_albums(self):
        """Test clicking Albums link and verifying navigation"""
        self.home_page.click_albums_link()

        assert self.home_page.verify_url_contains("/albums"), \
            "URL should contain /albums"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert '"userId"' in content, "Albums should contain userId field"
        assert '"title"' in content, "Albums should contain title field"

    def test_navigate_to_photos(self):
        """Test clicking Photos link and verifying navigation"""
        self.home_page.click_photos_link()

        assert self.home_page.verify_url_contains("/photos"), \
            "URL should contain /photos"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert '"albumId"' in content, "Photos should contain albumId field"
        assert '"url"' in content, "Photos should contain url field"

    def test_navigate_to_todos(self):
        """Test clicking Todos link and verifying navigation"""
        self.home_page.click_todos_link()

        assert self.home_page.verify_url_contains("/todos"), \
            "URL should contain /todos"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert '"userId"' in content, "Todos should contain userId field"
        assert '"completed"' in content, "Todos should contain completed field"

    def test_navigate_to_users(self):
        """Test clicking Users link and verifying navigation"""
        self.home_page.click_users_link()

        assert self.home_page.verify_url_contains("/users"), \
            "URL should contain /users"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert '"name"' in content, "Users should contain name field"
        assert '"email"' in content, "Users should contain email field"
        assert '"address"' in content, "Users should contain address field"

    @pytest.mark.parametrize("link_method,expected_path", [
        ("click_posts_link", "/posts"),
        ("click_comments_link", "/comments"),
        ("click_albums_link", "/albums"),
    ])
    def test_multiple_navigations(self, link_method, expected_path):
        """Test multiple navigations using parameterization"""
        # Get the method by name and call it
        getattr(self.home_page, link_method)()

        assert self.home_page.verify_url_contains(expected_path), \
            f"URL should contain {expected_path}"

        self.home_page.wait_for_json_content()
        content = self.home_page.get_json_content()
        assert len(content) > 100, "Should have substantial JSON content"