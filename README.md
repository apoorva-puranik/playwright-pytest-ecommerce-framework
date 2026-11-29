# Playwright + Pytest E-commerce Test Framework

UI and API test automation framework in **Python**, built with **Playwright** and **Pytest**.

- **UI tests** on [Sauce Demo](https://www.saucedemo.com), a demo e-commerce site: login, sorting, cart, checkout
- **API tests** on [DummyJSON](https://dummyjson.com), a free REST API: status codes and JSON schema validation

## Problem

My background is enterprise test automation with Tricentis Tosca on SAP. This project rebuilds the same ideas (reusable modules, data-driven test cases, tagged execution lists, logs on failure) on an open-source, code-first stack that lives in Git.

## Approach

| Need | How it's done here | Tosca equivalent |
|---|---|---|
| Reusable UI elements and actions | **Page Object Model** (`pages/`) | Modules + reusable test step blocks |
| Shared setup (login, API client) | **Pytest fixtures** in `conftest.py` | Precondition / setup blocks |
| Same test, many data rows | **`@pytest.mark.parametrize`** + `data/test_data.py` | TestCase Design / TestSheets |
| Run a subset | **Markers**: `smoke`, `regression`, `ui`, `api` | Execution lists |
| Waiting for the UI | Playwright **auto-waiting** + `expect` | WaitOn / synchronization |
| Debugging failures | **Traces + screenshots on failure**, **HTML report** | Execution logs + screenshots |
| API checks | Playwright `APIRequestContext` + **jsonschema** | API Scan / webservice tests |

## Architecture

```mermaid
flowchart TD
    T["tests/ui/*.py<br/>(what to test)"] --> P["pages/*.py<br/>Page Objects (how to interact)"]
    T --> D["data/test_data.py<br/>(test data)"]
    T --> F["conftest.py<br/>fixtures: logged_in_page, api"]
    P --> PW["Playwright browser<br/>(Chromium)"]
    PW --> SD[("saucedemo.com")]
    A["tests/api/*.py"] --> F
    A --> S["tests/api/schemas.py<br/>JSON schemas"]
    F --> RQ["Playwright APIRequestContext"]
    RQ --> DJ[("dummyjson.com")]
    CFG["pytest.ini<br/>markers, traces, HTML report"] -.-> T
    CFG -.-> A
```

## Project structure

```
playwright-pytest-ecommerce-framework/
├── config.py               # base URLs
├── conftest.py             # shared fixtures
├── pytest.ini              # markers, report, trace and screenshot settings
├── requirements.txt        # pinned dependencies
├── data/
│   └── test_data.py        # users, invalid logins, customer details
├── pages/                  # Page Object Model
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
└── tests/
    ├── ui/
    │   ├── test_login.py       # valid, invalid (5 data rows), locked-out user
    │   ├── test_inventory.py   # sort by name and price, add/remove from cart
    │   └── test_checkout.py    # cart contents, end-to-end checkout, required fields
    └── api/
        ├── schemas.py
        └── test_products_api.py  # get, list with limit, search, 404, create
```

**25 tests:** 18 UI and 7 API.

## How to run

Requires Python 3.12+ (developed on 3.13, Windows 11).

```powershell
git clone https://github.com/apoorva-puranik/playwright-pytest-ecommerce-framework.git
cd playwright-pytest-ecommerce-framework
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

| Command | What it runs |
|---|---|
| `pytest` | everything (headless) |
| `pytest -m smoke` | smoke tests only |
| `pytest -m api` | API tests only |
| `pytest -m "ui and regression"` | UI regression tests |
| `pytest --headed --slowmo 500` | watch the browser |
| `pytest --browser firefox` | run on Firefox (after `playwright install firefox`) |

**Reports and debugging**
- HTML report: `reports/report.html`, created on every run
- When a test fails, its trace and screenshot are saved in `test-results/`. Open a trace with:
  ```powershell
  playwright show-trace test-results\<test-folder>\trace.zip
  ```

## Report

<!-- TODO: add a screenshot of reports/report.html as docs/report.png -->

## Next improvements

- AI-assisted self-healing locators: when a locator breaks, suggest a working replacement from the page's DOM
- Run the suite automatically on every push with GitHub Actions
- Parallel execution with `pytest-xdist`
- Cross-browser runs (Firefox, WebKit)
