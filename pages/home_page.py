"""
Home Page Object for JSONPlaceholder website.
Encapsulates interactions with the homepage.
"""
from playwright.sync_api import Page

from config.config import config
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for JSONPlaceholder homepage"""

    # URL
    URL = f"{config.BASE_URL}/"

    # Selectors
    POSTS_LINK = "/posts"
    COMMENTS_LINK = "/comments"
    ALBUMS_LINK = "/albums"
    PHOTOS_LINK = "/photos"
    TODOS_LINK = "/todos"
    USERS_LINK = "/users"

    # Content selectors
    PRE_ELEMENT = "pre"
    BODY = "body"

    def __init__(self, page: Page):
        super().__init__(page)

    def navigate(self) -> None:
        """Navigate to the homepage"""
        self.navigate_to(self.URL)

    def click_posts_link(self) -> None:
        """Click the /posts link"""
        self.click_link(self.POSTS_LINK)

    def click_comments_link(self) -> None:
        """Click the /comments link"""
        self.click_link(self.COMMENTS_LINK)

    def click_albums_link(self) -> None:
        """Click the /albums link"""
        self.click_link(self.ALBUMS_LINK)

    def click_photos_link(self) -> None:
        """Click the /photos link"""
        self.click_link(self.PHOTOS_LINK)

    def click_todos_link(self) -> None:
        """Click the /todos link"""
        self.click_link(self.TODOS_LINK)

    def click_users_link(self) -> None:
        """Click the /users link"""
        self.click_link(self.USERS_LINK)

    def get_json_content(self) -> str:
        """
        Get the JSON content displayed in the <pre> element

        Returns:
            JSON string content
        """
        return self.get_text_content(self.PRE_ELEMENT)

    def wait_for_json_content(self) -> None:
        """Wait until the JSON response has fully loaded into the <pre> element"""
        self.page.wait_for_load_state("load")
        self.wait_for_selector(self.PRE_ELEMENT)

    def is_on_homepage(self) -> bool:
        """
        Check if currently on homepage

        Returns:
            True if on homepage, False otherwise
        """
        return self.page.url == self.URL or self.page.url == self.URL.rstrip('/')

    def verify_url_contains(self, expected_path: str) -> bool:
        """
        Verify URL contains expected path

        Args:
            expected_path: Expected path in URL

        Returns:
            True if URL contains path
        """
        return expected_path in self.page.url