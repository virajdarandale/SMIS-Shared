# SMIS · Stock Market Intelligence System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-8.x-646CFF?logo=vite&logoColor=white)](https://vitejs.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-v4-38B2AC?logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

An equity research terminal and decision-support workspace designed for Indian stock markets (NSE equities).

SMIS brings together **live market streaming**, **clear quantitative scoring**, **portfolio stress tests**, and an **in-depth AI research copilot** to help you study companies with real data instead of surface-level headlines.

---

## ⚡ Tech Stack & Visual Design

| Layer | Technologies | What It Does |
|:---|:---|:---|
| **Frontend** | React 19, TypeScript, Vite, Tailwind CSS v4, Lucide Icons | Fast single-page interface with clean layouts, dark/light themes, and smooth updates |
| **Backend** | Python 3.10+, FastAPI, Uvicorn, Pydantic v2 | High-performance asynchronous API for data processing and business logic |
| **Real-Time Data** | WebSockets, `yfinance.AsyncWebSocket` | Sub-second tick streaming (`/ws/market`) with automatic reconnect handling |
| **AI & Quantitative ML** | Groq Cloud (Qwen / Llama 3), SHAP, Scikit-Learn | Fast financial reasoning, multi-factor scoring, and explainable score breakdowns |
| **Database & Cache** | SQLAlchemy 2.0, SQLite | Lightweight local persistence for portfolios, watchlists, and research notes |
| **Market Calendar** | Custom NSE trading session state machine | Distinguishes live trading (09:15–15:30 IST) from after-hours, weekends, and holidays |

### Thoughtful Visual Details
* **Easy on the Eyes:** Midnight Navy dark mode for long research sessions, with a clean Light mode for daylight reading.
* **Stable Numbers:** Prices and financial metrics use monospace tabular numbers (`tnum`) so text never wobbles or shifts when live ticks arrive.
* **Instant Tick Cues:** Subtle emerald green flash on upticks and crimson red flash on downticks.
* **Global Search (`Cmd/Ctrl + K`):** Quick jump palette to search any stock, workspace, or tool instantly.
* **Always-Available Copilot Drawer:** A slide-out panel on the right so you can chat with the research assistant without leaving your current chart.

---

## 📊 Core Workspaces & Capabilities

### 1. Market Radar & Daily Briefing (`/briefing`)
Get a quick read on overall market health before the opening bell:
* **Market Pulse:** Real-time sentiment gauge combining index trends against moving averages, advance/decline volume, India VIX volatility levels, and institutional (FII/DII) money flows.
* **Sector Map:** Live performance snapshot across 8 major sectors (IT, Banks, Energy, Auto, FMCG, Pharma, Metals, Infra).
* **Upcoming Triggers:** Calendar of key macro catalysts like RBI policy meetings, inflation numbers, and quarterly corporate earnings.

### 2. AI Research Copilot
A conversational research partner that knows your data:
* **Natural Dialogue:** Ask questions in plain English—like *"Compare TCS and Infosys on profit margins and dividend yield"* or *"Find high-quality stocks trading at a discount to their 5-year median P/E"*.
* **Grounded in Real Data:** Cross-checks answers against audited financial statements and official market closes, avoiding made-up numbers.
* **Zero Downtime Fallback:** If internet or AI APIs are temporarily unavailable, an offline quantitative engine automatically takes over calculations.

### 3. Stock Universe Screener (`/universe`)
Filter and rank the market efficiently:
* **Multi-Factor Filters:** Filter by market capitalization, ROCE, historical P/E discount, debt burden, and composite quant scores.
* **Inline Mini Charts:** 30-day sparklines right inside table rows so you can spot price momentum at a glance.
* **Side-by-Side Comparison:** Pin up to 4 companies simultaneously to evaluate differences in valuation, leverage, and margins.

### 4. Company Dossier & Score Breakdown (`/stock/:symbol`)
Deep-dive into individual equities beyond surface ratios:
* **4-Pillar Scorecard:** Transparent 0–100 score broken into Quality (margins & return on capital), Solvency (debt & interest cover), Valuation (discount to 5-year median), and Technical Momentum.
* **Fair Value Range:** Visual bands showing where the stock currently trades relative to historical valuation norms.
* **Interactive Charts:** Clean candlestick and line charts with 20/50/200 EMA overlays and volume bars.

### 5. Portfolio Doctor & Stress Lab (`/portfolio`)
Understand what really drives your risk:
* **Portfolio Health:** Track invested capital, current market value, unrealized returns, weighted score, and sector weights.
* **Scenario Stress Tests:** Simulate realistic shocks—such as a broad market drop of 10%, a banking liquidity squeeze, or a crude oil surge—and see estimated rupee (₹) and percentage impact on each position.
* **Correlation Heatmap:** Uncovers hidden co-movements so you don't accidentally hold multiple stocks sensitive to the exact same risk.

### 6. Quant Lab & Factor Backtesting (`/model-lab`)
Build, customize, and backtest your own scoring logic:
* **Interactive Weight Sliders:** Adjust how much weight to give Quality, Value, Momentum, or Solvency and see rankings recalculate in real time.
* **Historical Backtesting:** Test custom strategies against the NIFTY 50 over 1, 3, and 5-year periods, with realistic 15 bps trading fees factored in.
* **SHAP Score Attribution:** Waterfall charts that show you exactly which metrics boosted or penalized each company's score.
* **Historical Analogues:** Identifies past Indian market periods with similar valuation and margin characteristics.

### 7. Thesis Guardian (`/thesis`)
Keep your investment decisions disciplined:
* **Milestone Rules:** Define explicit criteria when taking a position (e.g. minimum ROCE of 18%, net debt-to-equity below 0.5x).
* **Contradiction Watch:** Automatically flags when newly released quarterly earnings or corporate announcements violate your initial thesis.

---

## 🏗️ System Architecture

```
┌────────────────────────────────────────────────────────┐
│                   React 19 Frontend                    │
│      Vite · TypeScript · Tailwind CSS · Lucide UI       │
└───────────────────────────▲────────────────────────────┘
                            │  HTTP REST / WebSocket Feed
┌───────────────────────────┴────────────────────────────┐
│                    FastAPI Backend                     │
│               Uvicorn · Python 3.10+                   │
├───────────────────────────┬────────────────────────────┤
│  Market Data & Streaming  │   Quantitative Research    │
│  • yfinance Async WS      │   • Multi-Pillar Scoring   │
│  • NSE Calendar Engine    │   • SHAP Explainability    │
│  • Live WebSocket Server  │   • Factor Backtesting     │
├───────────────────────────┴────────────────────────────┤
│                  AI Copilot Engine                     │
│  • Groq API (Qwen / Llama 3) · Local Rule Fallback     │
└────────────────────────────────────────────────────────┘
```

The frontend connects to the backend through two high-efficiency channels:
1. **HTTP REST Endpoints:** Deliver cached stock profiles, balance sheet fundamentals, screener results, and backtest simulations in under 25ms.
2. **Bi-Directional WebSocket (`/ws/market`):** Multiplexes live quotes and ticker changes directly from market feeds into React components with less than 100ms render latency.

---

## ⚖️ Regulatory Compliance & Disclaimer

SMIS is an equity research, financial analysis, and decision-support terminal built for informational and educational purposes only.

* **Not Investment Advice:** SMIS is not registered with the Securities and Exchange Board of India (SEBI) as an Investment Adviser or Research Analyst. Nothing produced by this platform constitutes investment, financial, legal, or tax advice.
* **Market Risk Notice:** Investing and trading in equities carries significant market risk. Past performance and backtested models do not guarantee future returns. Always perform your own due diligence or consult a licensed financial advisor before making investment decisions.

---

## 🛡️ License

This project is licensed under the [Apache License 2.0](LICENSE).
