#!/usr/bin/env python3
"""Cross-platform launcher for AI-SMIS Backend and Frontend."""

import os
import sys
import subprocess
import signal
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "backend"
FRONTEND_DIR = ROOT_DIR / "frontend"

if os.name == "nt":
    VENV_PYTHON = BACKEND_DIR / "venv" / "Scripts" / "python.exe"
else:
    VENV_PYTHON = BACKEND_DIR / "bin" / "python"


def main():
    if not VENV_PYTHON.exists():
        print("[ERROR] Virtual environment not found. Please run 'python setup_environment.py' first.")
        sys.exit(1)

    print("=======================================================")
    print("  Starting AI-SMIS Platform (Backend + Frontend)")
    print("=======================================================")
    print("  • Backend:  http://127.0.0.1:8000 (API & Docs)")
    print("  • Frontend: http://127.0.0.1:5173 (Web Application)")
    print("  Press Ctrl+C to stop both servers.")
    print("=======================================================\n")

    # Start Backend
    backend_proc = subprocess.Popen(
        [str(VENV_PYTHON), "run.py"],
        cwd=str(BACKEND_DIR)
    )

    # Start Frontend
    frontend_proc = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=str(FRONTEND_DIR),
        shell=(os.name == "nt")
    )

    def handle_sigint(sig, frame):
        print("\nStopping services...")
        backend_proc.terminate()
        frontend_proc.terminate()
        backend_proc.wait()
        frontend_proc.wait()
        print("Services stopped.")
        sys.exit(0)

    signal.signal(signal.SIGINT, handle_sigint)

    try:
        backend_proc.wait()
        frontend_proc.wait()
    except KeyboardInterrupt:
        handle_sigint(None, None)


if __name__ == "__main__":
    main()
