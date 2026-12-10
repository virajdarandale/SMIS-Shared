# AI-SMIS · Team Onboarding & Cross-System Setup Guide

This guide ensures any developer or teammate can clone this repository, run it on their system (Windows, macOS, or Linux), and pair-program with **Antigravity** with **zero configuration errors**.

---

## 1. System Prerequisites

Ensure the following tools are installed on the host machine before cloning:

| Requirement | Minimum Version | Recommended | Verification Command |
| :--- | :--- | :--- | :--- |
| **Node.js** | `>= 18.0.0` | `20.x` or `22.x` LTS | `node -v` |
| **npm** | `>= 9.0.0` | `10.x+` | `npm -v` |
| **Python** | `>= 3.10` | `3.11`, `3.12`, or `3.13` | `python --version` (or `python3 --version`) |
| **Git** | `>= 2.30` | Latest | `git --version` |

> [!IMPORTANT]
> On Windows, ensure Python is added to your system `PATH`. On macOS/Linux, substitute `python` with `python3` and `pip` with `pip3` if aliases are not configured.

---

## 2. Quick-Start Setup (Step-by-Step)

### Step 1: Clone the Repository
```bash
git clone <YOUR_GITHUB_REPO_URL>
cd ai-smis
```

---

### Step 2: Backend Setup (FastAPI + Python)

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment (Strongly Recommended)**:
   - **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
     *(If script execution is restricted on Windows PowerShell, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`)*
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. Install required Python dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create local environment file:
   - **Windows:**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **macOS / Linux:**
     ```bash
     cp .env.example .env
     ```

5. Run the Backend Server:
   ```bash
   python run.py
   ```
   - Verify: Backend runs at `http://127.0.0.1:8000`
   - Swagger API Documentation: `http://127.0.0.1:8000/docs`
   - Root Health Check: `http://127.0.0.1:8000/`

---

### Step 3: Frontend Setup (React 19 + TypeScript + Vite + Tailwind v4)

Open a **new terminal tab/window**:

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install npm packages:
   ```bash
   npm install
   ```

3. Create local environment file:
   - **Windows:**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **macOS / Linux:**
     ```bash
     cp .env.example .env
     ```

4. Start the Frontend Dev Server:
   ```bash
   npm run dev -- --host 127.0.0.1 --port 5173
   ```
   - Access the platform: `http://127.0.0.1:5173`

---

## 3. Verifying the Installation (Zero-Error Checklist)

Run these checks to confirm everything is working properly:

### 1. Test Backend Pipeline
From the `backend/` directory with virtualenv active:
```bash
python -m tests.test_financials
python -m tests.test_scoring
python -m tests.test_e2e_workflow
```
*Expected: "ALL 10 SECTIONS OF THE SPECIFICATION WORKFLOW PASSED 100%!"*

### 2. Verify Frontend Build
From the `frontend/` directory:
```bash
npm run build
```
*Expected: Clean Vite production bundle (`dist/`) generated in ~2-3 seconds with 0 TypeScript errors.*

---

## 4. Key Architecture & Technology Details for Teammates

1. **Frontend Styling (Tailwind CSS v4)**:
   - This project uses `@tailwindcss/postcss` with Tailwind v4.
   - Do **NOT** install Tailwind v3 config plugins.
   - Colors are defined via CSS variables in [`src/index.css`](file:///frontend/src/index.css) to support seamless switching between **Midnight Navy Terminal** (default) and **Light Porcelain Editorial**.
   - Always use theme-aware utility classes (`bg-panel`, `bg-canvas`, `bg-surface`, `text-ink`, `text-slate-muted`, `border-hairline`, `bg-cobalt`). Never hardcode `bg-white` or dark hex codes.

2. **Backend Architecture**:
   - Modular monolith located in `backend/app/`:
     - `domain/`: Pure models and schemas (Stocks, Screener, Portfolio, Thesis, Model Lab).
     - `application/`: Business logic and service orchestration.
     - `infrastructure/`: Seed datasets (`INDIAN_STOCKS_DATA`, `MARKET_OVERVIEW_DATA`) and data provider adapters.
     - `ml/`: Scoring engine, SHAP tree attribution explainer, and historical analogue matches.
     - `api/v1/`: Typed FastAPI routers.

3. **CORS & Port Alignment**:
   - Backend expects frontend on `http://localhost:5173` or `http://127.0.0.1:5173`.
   - Frontend defaults to `http://localhost:8000/api/v1` via `VITE_API_BASE`.

---

## 5. Working with Google Antigravity on Teammate's Laptop

When opening this project in **Antigravity**:

1. **Open Workspace Root**: Open the top-level `ai-smis` folder (containing both `backend/` and `frontend/`).
2. **Context Auto-Detection**: Antigravity automatically parses `README.md`, `TEAM_ONBOARDING.md`, `package.json`, and `requirements.txt`.
3. **Common Prompts for Antigravity**:
   - *"Run both backend and frontend servers as background daemons."*
   - *"Run the e2e test suite and verify all 10 modules pass."*
   - *"Add a new technical indicator to the PriceChart component."*
   - *"Audit dark mode theme contrast on any newly created component."*

---

## 6. Troubleshooting Common Issues

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| `ModuleNotFoundError: No module named 'app'` | Running tests without backend in Python path | Run from `backend/` directory or run `python -m tests.test_scoring` |
| `Port 8000 or 5173 already in use` | Zombie background process running | Kill old process: `Get-Process python, node \| Stop-Process` (Windows) or `killall python3 node` (macOS/Linux) |
| `Execution of scripts is disabled on this system` | Windows PowerShell execution policy | Run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` |
| `Tailwind classes not rendering` | Tailwind v4 import mismatch | Ensure `frontend/src/index.css` has `@import "tailwindcss";` and `@config "../tailwind.config.js";` |
| `CORS Error in Browser Console` | Backend not running on port 8000 | Verify backend is live at `http://127.0.0.1:8000/` |
