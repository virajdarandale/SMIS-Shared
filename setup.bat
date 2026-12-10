@echo off
setlocal
cd /d "%~dp0"

echo =======================================================
echo   AI-SMIS Automated Environment Setup
echo =======================================================
echo.

where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python was not found in your system PATH.
    echo Please install Python 3.10+ from https://www.python.org/downloads/
    echo and ensure "Add Python to PATH" is checked during installation.
    pause
    exit /b 1
)

python setup_environment.py

if %ERRORLEVEL% equ 0 (
    echo.
    echo Setup completed successfully! You can now launch the project using start.bat
) else (
    echo.
    echo [ERROR] Setup encountered an issue. Please review the messages above.
)

pause
