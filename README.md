# pytest-automation-framework

API and UI test automation with pytest, written against the public
[JSONPlaceholder](https://jsonplaceholder.typicode.com/) API and site, plus a small pandas
ETL job with data tests. Results are reported with Allure.

- **API tests** (`tests/api/`): requests-based CRUD, filtering, relationship, response-time and
  schema tests for posts, comments and users. Responses are validated against strict
  [pydantic](https://docs.pydantic.dev/) models (`utils/models.py`).
- **UI tests** (`tests/ui/`): pytest-playwright tests using a page object (`pages/`) that
  navigate the site and compare the displayed JSON with baselines in `test_data/`.
- **Data tests** (`tests/data/`): tests for the ETL in `src/etl_process.py`, run on temporary
  files.

The API and UI tests hit the live public site, so they need network access.

## Layout

```
config/config.py           BASE_URL, timeout, endpoints
utils/api_client.py        requests-based client (context manager) with status, timing and schema checks
utils/models.py            pydantic models for Post, Comment, User
pages/                     Playwright page objects
tests/api|ui|data/         test suites
test_data/                 expected UI content (regenerate with generate_baseline_data.py)
src/                       data generator and ETL job
data/                      ETL input (source_users.csv) and output (processed_users.json)
conftest.py                browser context (1920x1080, Playwright trace on failure attached to Allure)
```

## Setup

Requires Python 3.11+ (CI uses 3.12).

```bash
git clone https://github.com/ithaimeier/pytest-automation-framework.git
cd pytest-automation-framework
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
playwright install chromium
```

To view Allure reports you also need the [Allure CLI](https://allurereport.org/docs/install/)
(`brew install allure` on macOS).

## Configuration

| Variable          | Default                                | Used for                         |
| ----------------- | -------------------------------------- | -------------------------------- |
| `BASE_URL`        | `https://jsonplaceholder.typicode.com` | API base URL and UI home page    |
| `REQUEST_TIMEOUT` | `10`                                   | HTTP request timeout, in seconds |

```bash
BASE_URL=http://localhost:3000 pytest tests/api
```

## Running tests

```bash
pytest                                  # everything
pytest tests/api                        # API tests
pytest tests/data                       # ETL tests
pytest tests/ui --browser chromium      # UI tests, headless
pytest tests/ui --headed --slowmo 500   # UI tests in a visible browser
ruff check .                            # lint
```

Every run writes Allure results to `allure-results/` and an HTML report to
`reports/report.html` (set in `pytest.ini`).

## Reports and traces

```bash
allure serve allure-results                               # build and open the report
allure generate allure-results --clean -o allure-report   # or build a static report
```

When a UI test fails, its Playwright trace is saved to `test-results/<test>-<browser>/trace.zip`
and attached to the test in Allure. Open it with `playwright show-trace <path>` or at
https://trace.playwright.dev.

## ETL job

```bash
python src/data_generator.py   # writes 50 random users to data/source_users.csv
python src/etl_process.py      # keeps Active users, adds a 10% bonus, writes data/processed_users.json
```

`run_etl_pipeline(input_file, output_file)` takes the paths as arguments (defaulting to the
files above) and raises `ValueError` if the CSV is missing a required column.

## UI baselines

`python generate_baseline_data.py` fetches the first three posts, comments and albums from the
API and rewrites `test_data/expected_*.json`.

## CI

`.github/workflows/tests.yml` runs on every push and pull request: ruff, the API and data tests,
then the UI tests in headless Chromium. The `allure-results` directory is uploaded as a build
artifact; download it and run `allure serve allure-results` to view the report.

## License

MIT, see [LICENSE](LICENSE).
