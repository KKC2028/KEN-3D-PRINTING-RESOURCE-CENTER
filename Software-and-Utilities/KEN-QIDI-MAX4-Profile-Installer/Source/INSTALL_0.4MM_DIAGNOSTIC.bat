@echo off
setlocal
cd /d "%~dp0"
where py.exe >nul 2>&1
if not errorlevel 1 (
  py -3 "%~dp0ken_console.py" --nozzle 0.4 --install --close-studio
  pause
  exit /b
)
where python.exe >nul 2>&1
if not errorlevel 1 (
  python "%~dp0ken_console.py" --nozzle 0.4 --install --close-studio
  pause
  exit /b
)
echo Python 3.10 or newer is required. No automatic download is performed.
pause
