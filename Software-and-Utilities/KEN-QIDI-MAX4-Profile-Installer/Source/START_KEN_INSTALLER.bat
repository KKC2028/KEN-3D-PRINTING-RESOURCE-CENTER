@echo off
setlocal
cd /d "%~dp0"
where py.exe >nul 2>&1
if not errorlevel 1 (
  py -3 "%~dp0ken_installer.py"
  if errorlevel 1 pause
  exit /b
)
where python.exe >nul 2>&1
if not errorlevel 1 (
  python "%~dp0ken_installer.py"
  if errorlevel 1 pause
  exit /b
)
echo Python 3.10 or newer with Tkinter is required. No automatic download is performed.
pause
