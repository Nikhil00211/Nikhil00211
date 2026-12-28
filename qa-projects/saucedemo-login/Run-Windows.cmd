@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3.12 -m venv .venv || goto failed
)
set "PY=.venv\Scripts\python.exe"
"%PY%" -m pip install -r requirements.txt || goto failed
"%PY%" -m playwright install chromium || goto failed
set "SHOW_BROWSER=1"
"%PY%" test_login.py || goto failed
pause
exit /b 0
:failed
echo Setup or a test failed. Check the message above.
pause
exit /b 1
