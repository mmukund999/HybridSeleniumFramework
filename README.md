# HybridSeleniumFramework

## Playwright Python Real-Time Domain Example

This repository now includes a Playwright-based Python automation example that demonstrates a real-world e-commerce workflow (Sauce Demo) using a Page Object Model (POM) structure and API testing with ReqRes.

### Structure

```
playwright_framework/
  config/
    config.py
  pages/
    login_page.py
    inventory_page.py
    cart_page.py
    checkout_page.py
  tests/
    api/
      test_users_api.py
    ui/
      test_login.py
      test_inventory.py
      test_checkout.py
  utils/
    api_payloads.py
```

### Install Dependencies

```
python -m venv .venv
source .venv/bin/activate
pip install pytest playwright requests
python -m playwright install
```

### Run Tests

```
pytest playwright_framework/tests/ui -m ui
pytest playwright_framework/tests/api -m api
```

### Notes

- UI tests cover login scenarios, inventory sorting, cart actions, and a full checkout flow.
- API tests cover list, get, create, update, and delete user operations.
