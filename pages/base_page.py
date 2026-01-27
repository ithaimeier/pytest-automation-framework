"""
Base Page Object with common functionality.
All page objects inherit from this class.
"""
from playwright.sync_api import Page, expect


class BasePage:
    """Base class for all page objects"""

    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str) -> None:
        """
        Navigate to a specific URL

        Args:
            url: URL to navigate to
        """
        self.page.goto(url)

    def click_link(self, text: str, exact: bool = True, index: int = 1) -> None:
        """
        Click a link by text

        Args:
            text: Link text to click
            exact: Whether to match exact text (default: True)
            index: The element number to click (default: 1 for the first element)
        """
        self.page.get_by_role("link", name=text, exact=exact).nth(index - 1).click()

    def get_page_title(self) -> str:
        """Get the page title"""
        return self.page.title()

    def wait_for_url(self, url: str) -> None:
        """
        Wait for URL to match

        Args:
            url: Expected URL
        """
        self.page.wait_for_url(url)

    def get_text_content(self, selector: str) -> str:
        """
        Get text content of an element

        Args:
            selector: CSS selector

        Returns:
            Text content
        """
        return self.page.locator(selector).text_content()

    def is_element_visible(self, selector: str) -> bool:
        """
        Check if element is visible

        Args:
            selector: CSS selector

        Returns:
            True if visible, False otherwise
        """
        return self.page.locator(selector).is_visible()

    def wait_for_selector(self, selector: str, timeout: int = 5000) -> None:
        """
        Wait for element to be visible

        Args:
            selector: CSS selector
            timeout: Timeout in milliseconds
        """
        self.page.wait_for_selector(selector, timeout=timeout)