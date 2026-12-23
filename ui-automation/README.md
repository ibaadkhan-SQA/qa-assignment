# UI automation: saucedemo.com

Python, pytest and Playwright tests for login, products, cart and checkout.

The flows were recorded with Playwright's recorder (codegen), then rebuilt with page objects and checks. The raw recordings are kept in `recordings/`:

- `recorded_flow.py`: a full purchase, now `tests/test_purchase.py`
- `recorded_flow_2.py`: login retry, product details, cart changes and form errors, now spread across the other test files

## Setup

Needs Python 3.10 or newer (built with 3.14). Run these from the `ui-automation` folder.

Windows PowerShell:

```
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m playwright install chromium firefox
```

macOS or Linux: use `python3 -m venv .venv`, then `.venv/bin/python` in place of `.\.venv\Scripts\python`.

## Run

| Command | What it does |
| --- | --- |
| `.\.venv\Scripts\python -m pytest` | All tests on Chromium |
| `.\.venv\Scripts\python -m pytest --browser chromium --browser firefox` | All tests on both browsers |
| `.\.venv\Scripts\python -m pytest -m smoke` | Smoke tests only |
| `.\.venv\Scripts\python -m pytest -n 0 --headed --slowmo 500` | One at a time in a visible, slowed-down browser |

## Record a new flow

```
.\.venv\Scripts\python -m playwright codegen --target python-pytest --test-id-attribute data-test -o recordings/new_flow.py https://www.saucedemo.com/
```

## Reports

Every run writes `reports/report.html`. Failed tests also save a screenshot and a trace in `reports/artifacts`. To open a trace:

```
.\.venv\Scripts\python -m playwright show-trace <path to trace.zip>
```

## Configuration

`pytest.ini` holds the site URL, number of parallel workers and report settings.

- To test another URL, add `--base-url https://example.com`.
- To use another password, set the `SAUCE_PASSWORD` environment variable. The default is the public demo password shown on the login page.

## Structure

```
pytest.ini      Settings
conftest.py     Fixtures: page objects and a logged-in session
pages/          Page objects: locators and actions
data/           Users, products and checkout data
tests/          Test cases
recordings/     Raw recorder output, kept for reference and not run as a test
```

## Coverage

| Area | Tests |
| --- | --- |
| Purchase | Recorded flow: buy two products, download the PDF receipt, return to products |
| Login | Valid login, four rejected logins, retry after a wrong password, logout |
| Products | Product list, sorting by name and price in both directions |
| Product details | Matches the product list, remove from the details page |
| Cart | Remove from the products page and the cart, continue shopping, contents kept after reload |
| Checkout | Totals and tax, three required fields, correcting errors, fields with only a space |

## Known bug

The checkout form accepts a single space as the first name, last name or postal code, and the order can be completed.

- **Steps:** add a product, go to checkout, type a space in a field, click Continue.
- **Expected:** the "is required" error for that field.
- **Actual:** the overview page opens.

`test_fields_with_only_a_space_are_rejected` covers all three fields. It is marked as an expected failure (`xfail`), so it shows as "xfailed" in the results. If the site fixes the bug, the test fails as a reminder to remove the mark.

## Design decisions

- **Playwright with pytest:** Playwright waits for elements by itself. pytest provides fixtures, parametrized tests and plugins for reports and parallel runs.
- **Locators:** tests use the site's `data-test` attributes, or button roles and names. These change less often than CSS classes.
- **Waits:** there are no fixed sleeps. Playwright's `expect` assertions retry until they pass or time out.
- **Assertions in tests:** page objects only hold locators and actions, so each test shows what it checks.
- **Independent tests:** every test gets a new browser context and logs in itself, so tests can run in any order.
