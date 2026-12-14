"""
Pytest configuration and fixtures for the entire test suite.
Provides shared fixtures for both API and UI tests.
Integrates Playwright traces with Allure reports.
"""
import pytest
import allure
from playwright.sync_api import Page, Browser, BrowserContext
from pathlib import Path


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """
    Customize browser context arguments.
    This runs once per test session.
    """
    return {
        **browser_context_args,
        "viewport": {
            "width": 1920,
            "height": 1080,
        },
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="function")
def context(browser: Browser, browser_context_args, request):
    """
    Create a new browser context per test with tracing enabled.
    On failure, save the trace and attach it to the Allure report.
    """
    context = browser.new_context(**browser_context_args)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call is not None and rep_call.failed:
        trace_path = Path("test-results") / f"{request.node.name}-{browser.browser_type.name}" / "trace.zip"
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        context.tracing.stop(path=str(trace_path))
        allure.attach.file(
            str(trace_path),
            name="Playwright Trace",
            attachment_type=allure.attachment_type.ZIP,
            extension="zip",
        )
        allure.dynamic.link("https://trace.playwright.dev", link_type="trace_viewer", name="Open Trace Viewer")
        description = request.function.__doc__ or ""
        allure.dynamic.description(
            f"{description}\n\nTrace: `{trace_path}`. Open the attachment at "
            f"https://trace.playwright.dev or run `playwright show-trace {trace_path}`."
        )
    else:
        context.tracing.stop()

    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext):
    """
    Create a new page for each test.
    Automatically provided by pytest-playwright but we can customize.
    """
    page = context.new_page()
    yield page
    page.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test result for trace decision.
    This allows us to check if test failed when stopping trace.
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def pytest_configure(config):
    """
    Pytest configuration hook.
    Register custom markers.
    """
    config.addinivalue_line(
        "markers", "ui: mark test as UI test"
    )
    config.addinivalue_line(
        "markers", "api: mark test as API test"
    )
    config.addinivalue_line(
        "markers", "smoke: mark test as smoke test"
    )