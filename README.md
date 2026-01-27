# API Test Automation Framework

A robust, scalable Python automation framework for testing REST APIs. Built with pytest and designed for B2B SaaS testing scenarios.

## 🎯 Purpose

This framework demonstrates:
- Clean, maintainable test automation architecture
- API testing best practices (CRUD operations, schema validation, relationship testing)
- Professional code organization suitable for production environments
- Data-driven testing approaches
- Reusable components and utilities

## 🏗️ Architecture

```
api-automation-framework/
├── tests/              # Test suites organized by resource
├── utils/              # Reusable utilities (API client, test data)
├── config/             # Configuration management
├── reports/            # Test execution reports (auto-generated)
└── requirements.txt    # Python dependencies
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Clone the repository
```bash
git clone <your-repo-url>
cd api-automation-framework
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt

# Install Playwright browsers (required for UI tests)
playwright install

# Install Allure CLI (required to view reports)
# Mac:
brew install allure

# Windows (using Scoop):
scoop install allure
```

4. Verify installation
```bash
allure --version
playwright --version
```

## 🧪 Running Tests

### Run all tests (API + UI)
```bash
pytest
```

### Run only API tests
```bash
pytest tests/api/
# or
pytest -m api
```

### Run only UI tests
```bash
pytest tests/ui/
# or
pytest -m ui
```

### Run specific test file
```bash
pytest tests/api/test_posts.py
pytest tests/ui/test_navigation.py
```

### Run tests with markers
```bash
pytest -m smoke          # Run only smoke tests
pytest -m regression     # Run regression suite
```

### Playwright-specific options
```bash
# Run in headed mode (see browser)
pytest tests/ui/ --headed

# Run in specific browser
pytest tests/ui/ --browser firefox
pytest tests/ui/ --browser webkit
pytest tests/ui/ --browser chromium  # default

# Run with slow motion (for debugging)
pytest tests/ui/ --headed --slowmo 1000

# Run with video recording
pytest tests/ui/ --video on
```

### Run with verbose output
```bash
pytest -v
```

### Generate HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Generate and view Allure report
```bash
# Run tests (generates allure-results/)
pytest

# View Allure report (opens in browser)
allure serve allure-results

# Or generate static report
allure generate allure-results --clean -o allure-report
open allure-report/index.html
```

### View Playwright traces (for failed tests)
```bash
# Traces are automatically created for failed tests
# Find trace files in test-results/

# View a specific trace
playwright show-trace test-results/[test-name]/trace.zip

# Or drag & drop to: https://trace.playwright.dev
```

## 📊 Test Coverage

The framework includes comprehensive test coverage for both API and UI testing:

### API Tests (`tests/api/`)

#### Posts API (`test_posts.py`)
- ✅ Get all posts
- ✅ Get single post by ID
- ✅ Create new post
- ✅ Update existing post
- ✅ Delete post
- ✅ Filter posts by user
- ✅ Schema validation
- ✅ Parameterized tests for multiple IDs
- ✅ Error handling (404 for non-existent resources)

#### Users API (`test_users.py`)
- ✅ Get all users
- ✅ Get single user
- ✅ Create user
- ✅ Nested object validation (address, geo coordinates)
- ✅ Email format validation
- ✅ User-posts relationship testing
- ✅ Performance testing

#### Comments API (`test_comments.py`)
- ✅ Get all comments
- ✅ Get comments for specific post
- ✅ Create comment
- ✅ Schema validation
- ✅ Post-comment relationship testing
- ✅ Parameterized relationship tests

### UI Tests (`tests/ui/`)

#### Navigation Tests (`test_navigation.py`)
- ✅ Navigate to Posts page
- ✅ Navigate to Comments page
- ✅ Navigate to Albums page
- ✅ Navigate to Photos page
- ✅ Navigate to Todos page
- ✅ Navigate to Users page
- ✅ Verify URL changes after navigation
- ✅ Verify content loads after navigation
- ✅ Parameterized navigation tests

#### Content Validation Tests (`test_content_validation.py`)
- ✅ Validate Posts content matches expected baseline
- ✅ Validate Comments content matches expected baseline
- ✅ Validate Albums content matches expected baseline
- ✅ Validate data structure and types
- ✅ Validate total resource counts
- ✅ Parameterized count validation

## 🛠️ Key Features

### 1. **Dual Test Strategy - API + UI**
Full coverage with both backend API testing and frontend UI testing:
```python
# API Test
client = APIClient()
response = client.get('/posts')

# UI Test
home_page = HomePage(page)
home_page.click_posts_link()
```

### 2. **Reusable API Client**
Clean abstraction layer for HTTP operations:
```python
client = APIClient()
response = client.get('/posts')
```

### 3. **Page Object Model (POM)**
Maintainable UI test structure:
```python
home_page = HomePage(page)
home_page.click_posts_link()
content = home_page.get_json_content()
```

### 4. **Baseline Data Validation**
Expected content files for UI validation:
```python
expected = FileHelper.read_expected_content('posts')
# Compare against displayed content
```

### 5. **Centralized Configuration**
Environment-specific configs in `config/config.py`:
```python
from config.config import config
url = config.get_endpoint_url('posts')
```

### 6. **Test Data Management**
Organized test data in `utils/test_data.py` and `test_data/`:
```python
from utils.test_data import PostsTestData
client.post('/posts', json=PostsTestData.VALID_POST)
```

### 7. **Data-Driven Testing**
Parameterized tests for efficiency:
```python
@pytest.mark.parametrize("post_id", [1, 2, 3, 5, 10])
def test_get_multiple_posts(self, post_id):
    # Test runs 5 times with different IDs
```

### 8. **Comprehensive Validation**
- Status code validation
- Response time validation
- Schema validation
- Data type validation
- Relationship validation
- UI content validation

## 📈 Extending the Framework

### Adding New Test Suite
1. Create new file in `tests/` (e.g., `test_albums.py`)
2. Import necessary utilities
3. Follow the existing pattern:

```python
from utils.api_client import APIClient
from config.config import config

class TestAlbumsAPI:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.client = APIClient()
        yield
        self.client.close()
    
    def test_get_albums(self):
        response = self.client.get(config.ENDPOINTS['albums'])
        assert response.status_code == 200
```

### Adding New Test Data
Update `utils/test_data.py`:
```python
class AlbumsTestData:
    VALID_ALBUM = {
        "userId": 1,
        "title": "New Album"
    }
```

## 🔍 Best Practices Demonstrated

1. **Separation of Concerns**: Tests, utilities, and config are separate
2. **DRY Principle**: Reusable client and test data
3. **Clear Naming**: Descriptive test and method names
4. **Proper Assertions**: Meaningful assertion messages
5. **Setup/Teardown**: Proper resource management with fixtures
6. **Documentation**: Comprehensive docstrings
7. **Error Handling**: Tests for both happy and unhappy paths

## 🎓 Learning Resources

This framework tests the JSONPlaceholder API:
- API Docs: https://jsonplaceholder.typicode.com/

## 📝 Future Enhancements

- [ ] CI/CD integration (GitHub Actions)
- [ ] Allure reporting
- [ ] API response schema validation with jsonschema
- [ ] Authentication handling for secured APIs
- [ ] Database validation
- [ ] Contract testing
- [ ] Mock server integration for testing in isolation

## 👤 Author

Built as a portfolio project demonstrating professional API test automation skills.

## 📄 License

MIT License - Free to use and modify.