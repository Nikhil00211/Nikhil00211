# Sauce Demo login tests

Three independent browser tests for the public demo shop.

These three tests use Python, unittest and Playwright to check the public [Sauce Demo shop](https://www.saucedemo.com/). They use the sample accounts shown on its login screen. No personal account is needed.

| Case | What the user should see |
| --- | --- |
| Standard user with the demo password | The Products page loads with at least one Add to cart button. |
| Locked user with the demo password | Epic sadface: Sorry, this user has been locked out. |
| Standard user with a wrong password | Epic sadface: Username and password do not match any user in this service |

The two rejected logins look similar at first. Checking the full message catches a mix-up between a locked account and a typing mistake. Both cases also check that the login form is still available. Each test starts in a fresh browser session.

## Run on Windows

With Python 3.12 installed, open this project folder and double-click **Run-Windows.cmd** to set up the project and watch the tests. The first run downloads Playwright and Chromium. The terminal stays open so you can read the results.

### Manual setup

Use Python 3.12 and an internet connection. Extract the ZIP or clone the repository. Open PowerShell in the folder containing test_login.py and run these commands once.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

Run the tests whenever you want to check the login flow.

```powershell
.\.venv\Scripts\python.exe test_login.py
```

To watch the browser, set `$env:SHOW_BROWSER = "1"` before running the last command.

## Run on macOS or Linux

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python test_login.py
```

A successful run lists three tests and ends with `OK`. If the browser fails to launch, check that you installed Chromium using the same virtual environment. If the page takes too long to load, open the practice shop in your browser to check connectivity.

## AI assistance

ChatGPT helped write the Python tests and setup instructions and check the shop's responses. The tests only visit Sauce Demo.

## Verification

On 28 December 2026, all three tests passed against the public shop in a Linux workspace with Python 3.12, Playwright 1.62.0 and Chromium 158. The workspace used a proxy and a temporary browser context that ignored its certificate error. This project keeps normal certificate checks enabled. The Windows launcher has not been run on Windows.

For managed environments only, CHROMIUM_PATH selects an existing Chromium executable and QA_PROXY sets the browser proxy. Neither is needed for a typical local setup.
