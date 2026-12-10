#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

echo "======================================================="
echo "  AI-SMIS Automated Environment Setup"
echo "======================================================="
echo ""

if command -v python3 &>/dev/null; then
    python3 setup_environment.py
elif command -v python &>/dev/null; then
    python setup_environment.py
else
    echo "[ERROR] Python 3 was not found in your PATH."
    echo "Please install Python 3.10+ from https://www.python.org/downloads/"
    exit 1
fi
