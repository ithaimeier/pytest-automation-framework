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
def context(browser: Browser, request):
    """
    Create a new browser context for each test with tracing enabled.
    Ensures test isolation and captures traces on failure.
    Automatically attaches traces to Allure reports.
    """
    context = browser.new_context()

    # Start tracing before test
    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    # Stop tracing after test
    # Save trace only if test failed
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        trace_path = Path("test-results") / f"{request.node.name}-{browser.browser_type.name}" / "trace.zip"
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        context.tracing.stop(path=str(trace_path))

        # Attach trace to Allure report
        if trace_path.exists():
            # Attach the trace file as downloadable attachment
            allure.attach.file(
                str(trace_path),
                name="Playwright Trace",
                attachment_type=allure.attachment_type.ZIP,
                extension="zip"
            )

            # Add a link to trace.playwright.dev
            trace_viewer_url = "https://trace.playwright.dev"
            allure.dynamic.link(
                trace_viewer_url,
                link_type="trace_viewer",
                name="🔍 Open Trace Viewer"
            )

            # Add helpful description with instructions
            current_description = getattr(request.function, '__doc__', '') or ''
            trace_instructions = f"""

---

## 🔍 Debug Information

**Trace file location:** `{trace_path}`

### To view this trace:

**Option 1: Web Viewer (Easiest)**
1. Download the "Playwright Trace" attachment below
2. Go to [trace.playwright.dev](https://trace.playwright.dev)
3. Drag & drop the downloaded trace.zip file

**Option 2: Local Viewer**
```bash
playwright show-trace {trace_path}
```

The trace includes:
- 📸 Screenshots at each step
- 🌐 Network requests and responses
- 📝 Console logs
- 🎯 DOM snapshots
- ⏱️ Timeline of actions

            """
            allure.dynamic.description(current_description + trace_instructions)
    else:
        # Test passed, just stop tracing without saving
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