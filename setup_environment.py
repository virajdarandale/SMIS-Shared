#!/usr/bin/env python3
"""AI-SMIS Automated Team Onboarding & Dependency Checker.

Run this script on any machine (Windows, macOS, Linux) to:
1. Verify system prerequisites (Python >= 3.10, Node.js >= 18, npm).
2. Automatically create and configure the backend virtual environment (venv).
3. Automatically install or update all required Python packages (requirements.txt).
4. Automatically install all required Node.js / React packages (npm install).
5. Automatically generate local .env files from safe .env.example templates.
6. Verify imports and system health so the project runs immediately.
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

# ANSI colors for pleasant terminal feedback
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "backend"
FRONTEND_DIR = ROOT_DIR / "frontend"


def log_step(title: str):
    print(f"\n{BOLD}{BLUE}==>{RESET} {BOLD}{title}{RESET}")


def log_ok(msg: str):
    print(f"  {GREEN}[OK]{RESET} {msg}")


def log_info(msg: str):
    print(f"  {CYAN}[INFO]{RESET} {msg}")


def log_warn(msg: str):
    print(f"  {YELLOW}[WARN]{RESET} {msg}")


def log_err(msg: str):
    print(f"  {RED}[ERROR]{RESET} {msg}")


def check_python_version() -> bool:
    log_step("1. Verifying Python Version")
    major, minor, micro = sys.version_info[:3]
    py_ver = f"{major}.{minor}.{micro}"
    if (major, minor) < (3, 10):
        log_err(f"Python 3.10 or higher is required. Found Python {py_ver}.")
        print("  Please download and install modern Python from https://www.python.org/downloads/")
        return False
    log_ok(f"Python version: {py_ver} (meets requirement >= 3.10)")
    return True


def check_node_and_npm() -> bool:
    log_step("2. Verifying Node.js & npm")
    node_path = shutil.which("node")
    npm_path = shutil.which("npm")

    if not node_path:
        log_err("Node.js is not found in system PATH.")
        print("  Please download and install Node.js (LTS version) from https://nodejs.org/")
        return False

    try:
        node_ver = subprocess.check_output([node_path, "--version"], text=True).strip()
        log_ok(f"Node.js found: {node_ver}")
    except Exception as e:
        log_warn(f"Could not read Node.js version: {e}")

    if not npm_path:
        log_err("npm is not found in system PATH.")
        return False

    try:
        npm_ver = subprocess.check_output([npm_path, "--version"], text=True).strip()
        log_ok(f"npm found: {npm_ver}")
    except Exception as e:
        log_warn(f"Could not read npm version: {e}")

    return True


def setup_backend_venv() -> Path:
    log_step("3. Setting Up Python Virtual Environment")
    venv_dir = BACKEND_DIR / "venv"

    if os.name == "nt":
        venv_python = venv_dir / "Scripts" / "python.exe"
        venv_pip = venv_dir / "Scripts" / "pip.exe"
    else:
        venv_python = venv_dir / "bin" / "python"
        venv_pip = venv_dir / "bin" / "pip"

    if not venv_python.exists():
        log_info(f"Creating virtual environment in {venv_dir}...")
        subprocess.check_call([sys.executable, "-m", "venv", str(venv_dir)])
        log_ok("Virtual environment created successfully.")
    else:
        log_ok(f"Existing virtual environment detected at {venv_dir}")

    # Upgrade pip
    try:
        subprocess.check_call([str(venv_python), "-m", "pip", "install", "--upgrade", "pip", "--quiet"])
        log_ok("pip upgraded to latest version.")
    except Exception as e:
        log_warn(f"Non-critical: pip upgrade notice: {e}")

    return venv_python


def install_backend_dependencies(venv_python: Path) -> bool:
    log_step("4. Installing / Validating Backend Python Dependencies")
    req_file = BACKEND_DIR / "requirements.txt"
    if not req_file.exists():
        log_err(f"Missing requirements.txt in {BACKEND_DIR}")
        return False

    log_info("Checking and installing packages from requirements.txt...")
    try:
        subprocess.check_call([
            str(venv_python), "-m", "pip", "install", "-r", str(req_file)
        ])
        log_ok("All Python backend dependencies are installed and up to date.")
        return True
    except subprocess.CalledProcessError as e:
        log_err(f"Failed to install Python dependencies: {e}")
        return False


def install_frontend_dependencies() -> bool:
    log_step("5. Installing / Validating Frontend Node Dependencies")
    if not FRONTEND_DIR.exists():
        log_err(f"Frontend directory not found at {FRONTEND_DIR}")
        return False

    node_modules = FRONTEND_DIR / "node_modules"
    npm_path = shutil.which("npm")

    if not node_modules.exists():
        log_info("Installing npm packages for frontend (this may take a minute on first run)...")
        try:
            subprocess.check_call([npm_path, "install"], cwd=str(FRONTEND_DIR), shell=(os.name == "nt"))
            log_ok("Frontend dependencies installed successfully.")
        except subprocess.CalledProcessError as e:
            log_err(f"Failed to run npm install: {e}")
            return False
    else:
        log_ok("Frontend dependencies (node_modules) already present.")

    return True


def setup_environment_files():
    log_step("6. Initializing Local Environment Configuration Files (.env)")
    
    # Backend .env
    backend_env = BACKEND_DIR / ".env"
    backend_example = BACKEND_DIR / ".env.example"
    if not backend_env.exists() and backend_example.exists():
        shutil.copy(backend_example, backend_env)
        log_ok("Generated backend/.env from template (.env.example)")
    elif backend_env.exists():
        log_ok("backend/.env already exists.")
    else:
        log_warn("backend/.env.example not found.")

    # Frontend .env
    frontend_env = FRONTEND_DIR / ".env"
    frontend_example = FRONTEND_DIR / ".env.example"
    if not frontend_env.exists() and frontend_example.exists():
        shutil.copy(frontend_example, frontend_env)
        log_ok("Generated frontend/.env from template (.env.example)")
    elif frontend_env.exists():
        log_ok("frontend/.env already exists.")


def run_sanity_check(venv_python: Path) -> bool:
    log_step("7. Running Smoke Test Validation")
    test_code = (
        "import fastapi; import yfinance; import groq; import pydantic; "
        "print('Core modules imported cleanly!')"
    )
    try:
        res = subprocess.check_output(
            [str(venv_python), "-c", test_code],
            text=True,
            stderr=subprocess.STDOUT
        )
        log_ok(f"Environment check passed: {res.strip()}")
        return True
    except Exception as e:
        log_err(f"Module import verification failed: {e}")
        return False


def main():
    print(f"\n{BOLD}{CYAN}======================================================={RESET}")
    print(f"{BOLD}{CYAN}  AI-SMIS Stock Market Intelligence System - Setup Tool{RESET}")
    print(f"{BOLD}{CYAN}======================================================={RESET}")

    if not check_python_version():
        sys.exit(1)

    if not check_node_and_npm():
        sys.exit(1)

    venv_python = setup_backend_venv()

    if not install_backend_dependencies(venv_python):
        sys.exit(1)

    if not install_frontend_dependencies():
        sys.exit(1)

    setup_environment_files()

    if not run_sanity_check(venv_python):
        sys.exit(1)

    print(f"\n{BOLD}{GREEN}======================================================={RESET}")
    print(f"{BOLD}{GREEN}  SETUP COMPLETE! Your system is 100% ready to run.{RESET}")
    print(f"{BOLD}{GREEN}======================================================={RESET}\n")

    print(f"{BOLD}To start the platform:{RESET}")
    if os.name == "nt":
        print(f"  • Windows: Double-click {CYAN}start.bat{RESET} or run {CYAN}.\\start.ps1{RESET}")
    else:
        print(f"  • Terminal: Run {CYAN}python run_project.py{RESET}")

    print(f"\n{BOLD}Access Points:{RESET}")
    print(f"  • Web Application (Vite):  {CYAN}http://127.0.0.1:5173/{RESET}")
    print(f"  • Backend API & Docs:      {CYAN}http://127.0.0.1:8000/docs{RESET}")
    print(f"  • WebSocket Live Stream:   {CYAN}ws://127.0.0.1:8000/ws/market{RESET}\n")


if __name__ == "__main__":
    main()
