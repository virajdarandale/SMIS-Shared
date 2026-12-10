@echo off
setlocal
cd /d "%~dp0"

echo ========================================================
echo Starting AI-SMIS Stock Market Intelligence System
echo ========================================================
echo.

REM 1. Verify Python virtual environment
set PYTHON_EXE=backend\venv\Scripts\python.exe
if not exist "%PYTHON_EXE%" (
    echo [ERROR] Virtual environment not found at backend\venv
    echo Please run: python -m venv backend\venv and install dependencies.
    pause
    exit /b 1
)

REM 2. Check if port 8000 is already running
netstat -ano | findstr :8000 | findstr LISTENING >nul
if %ERRORLEVEL% equ 0 (
    echo [INFO] Backend is already running on port 8000.
) else (
    echo [1/2] Starting Backend on http://127.0.0.1:8000 ...
    start "AI-SMIS Backend (FastAPI)" cmd /c "%PYTHON_EXE% backend\run.py"
)

REM 3. Check if port 5173 is already running
netstat -ano | findstr :5173 | findstr LISTENING >nul
if %ERRORLEVEL% equ 0 (
    echo [INFO] Frontend is already running on port 5173.
) else (
    echo [2/2] Starting Frontend on http://127.0.0.1:5173 ...
    start "AI-SMIS Frontend (Vite)" cmd /c "npm --prefix frontend run dev"
)

echo.
echo ========================================================
echo Services Initialized!
echo --------------------------------------------------------
echo Frontend Application: http://127.0.0.1:5173
echo Backend API & Docs:   http://127.0.0.1:8000/docs
echo Unified Production:   http://127.0.0.1:8000
echo ========================================================
echo.
timeout /t 3 >nul
