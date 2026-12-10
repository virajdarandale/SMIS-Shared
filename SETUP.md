# AI-SMIS · Zero-Issue Setup & Execution Guide

This document is the single source of truth to clone, install dependencies, and run the **AI-SMIS (India Stock Market Intelligence System)** on any teammate's laptop (Windows, macOS, or Linux) with **zero configuration errors**.

---

## 1. Prerequisites Checklist

Before running any commands, verify that your machine has the required runtimes:

```bash
# 1. Node.js (v18.0.0 or higher, v20+ LTS recommended)
node -v

# 2. npm (v9.0.0 or higher)
npm -v

# 3. Python (3.10, 3.11, 3.12, or 3.13)
python --version   # or python3 --version

# 4. Git
git --version
```

---

## 2. One-Click Setup & Launch

If you want both services to start automatically with a single script:

### On Windows (PowerShell):
```powershell
.\start_dev.ps1
```
*(Or double-click `start_dev.bat`)*

### On macOS / Linux:
```bash
chmod +x start_dev.sh
./start_dev.sh
```

---

## 3. Manual Step-by-Step Setup 

If you prefer setting up step-by-step or running in separate terminal tabs:

### Step 1: Backend Setup (FastAPI)

Open Terminal 1:

```bash
# 1. Navigate to backend
cd backend

# 2. Create Python virtual environment
# Windows:
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux:
python3 -m venv venv
source venv/bin/activate

# 3. Install Python dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Create environment file from template
# Windows:
Copy-Item .env.example .env
# macOS / Linux:
cp .env.example .env

# 5. Start the backend server
python run.py
```

- **Backend Health Check:** `http://127.0.0.1:8000/`
- **Interactive Swagger Docs:** `http://127.0.0.1:8000/docs`

---

### Step 2: Frontend Setup (React 19 + TypeScript + Vite + Tailwind v4)

Open Terminal 2:

```bash
# 1. Navigate to frontend
cd frontend

# 2. Install Node dependencies
npm install

# 3. Create environment file from template
# Windows:
Copy-Item .env.example .env
# macOS / Linux:
cp .env.example .env

# 4. Start the frontend development server
npm run dev -- --host 127.0.0.1 --port 5173
```

- **Frontend Application:** `http://127.0.0.1:5173/`

---

## 4. AI Copilot Configuration (Groq API)

The AI Research Copilot supports native **Groq API** acceleration using **Llama 3.3 70B Versatile** (`llama-3.3-70b-versatile`) with automatic fallback to **Llama 3.1 8B Instant** (`llama-3.1-8b-instant`).

1. Get a free API key at [console.groq.com/keys](https://console.groq.com/keys).
2. Open `backend/.env` and paste your key:
   ```env
   GROQ_API_KEY=gsk_your_actual_key_here
   GROQ_MODEL=llama-3.3-70b-versatile
   ```
3. If no key is configured, the system gracefully falls back to its deterministic institutional rule-based quantitative engine, ensuring zero crashes and 100% test reproducibility.

---

## 5. Verification & Testing

Run these verification commands to ensure 100% compliance:

### 1. Backend ML & Workflow Test Suite
In the `backend/` directory (with virtualenv active):
```bash
python -m tests.test_financials
python -m tests.test_scoring
python -m tests.test_copilot
python -m tests.test_e2e_workflow
```
*Expected Output:*
```
ALL 10 SECTIONS OF THE SPECIFICATION WORKFLOW PASSED 100%!
```

### 2. Frontend Production Build Check
In the `frontend/` directory:
```bash
npm run build
```
*Expected Output:* Clean Vite build generated in ~2-3 seconds with zero TypeScript or bundling errors.

---

## 5. Giving this Project to Google Antigravity

When your teammate opens this repository in **Google Antigravity**:

1. **Open the workspace root folder** (`ai-smis`).
2. Copy and paste this prompt directly into Antigravity chat:

> *"Please inspect `SETUP.md`. Ensure backend dependencies in `requirements.txt` and frontend dependencies in `package.json` are installed, then start the FastAPI backend on port 8000 and the Vite frontend on port 5173 as background daemon processes. Run the test suite in `backend/tests/` to verify everything is operational."*

Antigravity will automatically:
- Recognize the virtual environment and node modules
- Start both services as background daemons without port conflicts
- Run the 10-section test suite and report health status

---

## 6. Port & Configuration Reference

| Service | Port | Base URL | Config Source |
| :--- | :--- | :--- | :--- |
| **Backend API** | `8000` | `http://127.0.0.1:8000` | `backend/.env` |
| **Frontend Web** | `5173` | `http://127.0.0.1:5173` | `frontend/.env` |
| **API Proxy** | `8000/api/v1` | `http://127.0.0.1:8000/api/v1` | `VITE_API_BASE` |

---

## 7. Prevention of Common Cross-Platform Errors

1. **`ModuleNotFoundError: No module named 'app'`**
   - **Fix:** Always run tests using module syntax (`python -m tests.test_scoring`) or set `PYTHONPATH=.` inside `backend/`.
2. **`Script execution disabled (PSSecurityException)`** on Windows PowerShell:
   - **Fix:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in your PowerShell session.
3. **`Port 8000 or 5173 is already in use`**:
   - **Windows:** Run `Get-Process python, node | Stop-Process`
   - **macOS / Linux:** Run `killall python3 node`
4. **Tailwind v4 Styling Issues**:
   - Do **NOT** install Tailwind v3 configuration plugins. Tailwind v4 uses `@tailwindcss/postcss` and loads all tokens dynamically through CSS variables defined in [`frontend/src/index.css`](file:///frontend/src/index.css).
