# 🧬 FinDNA AI — Gamified Financial DNA Assessment Platform

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-14.2+-000000.svg?logo=next.js&logoColor=white)](https://nextjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-3178C6.svg?logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3.4+-38B2AC.svg?logo=tailwind-css&logoColor=white)](https://tailwindcss.com)
[![License: Proprietary](https://img.shields.io/badge/CIMB_Group-FinTech_Innovation-ED1B24.svg)](https://www.cimb.com)

**FinDNA AI** is an institutional-grade, gamified behavioral wealth assessment and multi-agent AI platform developed for **CIMB Bank**. Traditional static risk questionnaires fail because investors often profess high risk tolerance but panic during actual market downturns. FinDNA AI replaces static forms with **4 high-stakes interactive behavioral simulations**, sub-second micro-telemetry tracking, and a **5-Agent AI pipeline** to synthesize a client's true psychological **Financial DNA**.

---

## 🏛️ System Architecture

```
                                    +-------------------------------------------------------------+
                                    |                Next.js 14 Frontend Platform                 |
                                    |  (Tailwind CSS + Framer Motion + Recharts + Lucide Icons)   |
                                    +-------------------------------------------------------------+
                                                                   |
                            +--------------------------------------+--------------------------------------+
                            |                                                                             |
                            v                                                                             v
            +-------------------------------+                                             +-------------------------------+
            |     Retail Client Portal      |                                             |    RM Intelligence Portal     |
            |  * 4 Gamified Mission Arenas  |                                             |  * Client Portfolio Roster    |
            |  * 6-Axis Radar Visualizer    |                                             |  * Behavioral Drift Alerts    |
            |  * DNA Archetype Profile      |                                             |  * 1-Click AI Briefing Packs  |
            |  * CIMB Product Shelf         |                                             |  * Suitability Audit Logs     |
            |  * Real-Time AI Coach (SSE)   |                                             |                               |
            +-------------------------------+                                             +-------------------------------+
                                            \                                             /
                                             \                                           /
                                              v                                         v
                                    +-------------------------------------------------------------+
                                    |              FastAPI Asynchronous Backend Core              |
                                    |    (OpenAPI 3.1, RFC 7807 Errors, Pydantic v2 Validation)   |
                                    +-------------------------------------------------------------+
                                                                   |
                                    +-------------------------------------------------------------+
                                    |              5-Agent Multi-Agent AI Ecosystem               |
                                    +-------------------------------------------------------------+
                                    | 1. Behavioral Observer Agent  (Telemetry & Latency Jitter)  |
                                    | 2. Behavior Analysis Agent    (Psychometric Formulations)   |
                                    | 3. Financial DNA Agent        (Archetype Synthesis & Radar) |
                                    | 4. Recommendation Agent       (CIMB Product Matchmaking)    |
                                    | 5. Financial Coach Agent      (Real-Time SSE Streaming Nudge)
                                    +-------------------------------------------------------------+
                                                                   |
                                    +-------------------------------------------------------------+
                                    |               Persistence & Data Infrastructure             |
                                    |    * SQLite Async In-Memory (Zero-setup local development)  |
                                    |    * PostgreSQL + asyncpg (Enterprise Cloud Production)     |
                                    +-------------------------------------------------------------+
```

---

## 🎮 The 4 Gamified Behavioral Missions

| Mission | Arena Title | Psychological Framework | Key Metrics Computed |
|---|---|---|---|
| **Mission 1** | **The Treasure Choice** | **Prospect Theory** (Kahneman & Tversky) | Loss Aversion ($\lambda \ge 2.25$), Risk Tolerance ($R_T$), Decision Hesitation Latency. |
| **Mission 2** | **Market Crash Simulation** | **Emotional Resilience & Panic Under Stress** | Panic Selling Index ($PSI$), Drawdown Tolerance, Capitulation Threshold (-5% to -38%). |
| **Mission 3** | **Delayed Reward Challenge** | **Intertemporal Hyperbolic Discounting** (Mazur) | Discount Factor ($k$), Present Bias ($\beta$), Compounding Patience Score. |
| **Mission 4** | **Lifestyle & Shock Simulator**| **50/30/20 Budgeting & Financial Buffer** | Financial Discipline Score ($FDS$), Emergency Preparedness Ratio ($EPR$), Liquidity Buffer. |

---

## 🧬 6 Financial DNA Archetypes

The AI synthesis engine classifies client behavioral vectors into 6 institutional profiles:

1. 🎯 **The Calculated Strategist:** High analytical composure, balances calculated downside with strategic upside.
2. 🛡️ **The Cautious Preserver:** Prioritizes capital security, emergency cash buffers, and low-volatility fixed income.
3. 🚀 **The Dynamic Visionary:** Seeks transformative high-growth horizons and actively buys market dips.
4. 🏗️ **The Disciplined Builder:** Methodical compounder driven by strict cash-flow rules and regular dollar-cost averaging.
5. ⚡ **The Impulsive Opportunist:** High sensitivity to short-term market momentum, active trends, and FOMO.
6. 🧭 **The Balanced Explorer:** Adaptive portfolio mindset blending tactical upside with defensive core stability.

---

## 🤖 FinDNA Multi-Agent AI Ecosystem

1. **Behavioral Observer Agent:** Cleans raw sub-second client telemetry (hover switching, click jitter, hesitation latencies).
2. **Behavior Analysis Agent:** Calculates quantitative psychometric formulas and flags cognitive biases (*Loss Aversion, FOMO, Cash Hoarding, Herd Bias*).
3. **Financial DNA Agent:** Synthesizes the 6-axis radar vector and generates a personalized narrative report.
4. **Recommendation Agent:** Matches the client against the CIMB product shelf (*Unit Trusts, Sukuk, PRS, Structured Investments, High-Yield Savings*).
5. **Financial Coach Agent:** Interactive 24/7 financial guide providing conversational answers via Server-Sent Events (SSE).

---

## 📁 Repository Structure

```
monitoring-analysis/
├── apps/
│   ├── backend/                     # FastAPI Python backend service
│   │   ├── src/findna/
│   │   │   ├── features/            # Vertical slices (assessment, agents, dna, coach, rm)
│   │   │   ├── platform/            # Server, config, middleware, database infrastructure
│   │   │   └── main.py              # Application entry point & dependency wiring
│   │   ├── tests/                   # Pytest automated test suite (45/45 passing)
│   │   └── pyproject.toml           # Python dependencies & Ruff config
│   │
│   └── frontend/                    # Next.js 14 TypeScript web platform
│       ├── src/
│       │   ├── app/                 # App Router pages (/assessment, /dna, /rm-dashboard)
│       │   ├── components/          # Gamified mission wizards, radar visualizer, coach drawer
│       │   ├── hooks/               # Custom hooks (useAssessment, useCoachChat, useRM)
│       │   ├── lib/                 # Type-safe API client with offline fallback
│       │   └── types/               # TypeScript interfaces & API schemas
│       ├── package.json
│       └── tailwind.config.ts
│
├── docs/                            # Architectural specifications & frozen contracts
│   ├── api_contracts.md             # REST & SSE OpenAPI contract specifications
│   ├── db_contracts.md              # Database schemas & entity models
│   ├── design-ux.md                 # CIMB design tokens & UX specifications
│   └── project_conventions.md       # Engineering conventions & testing standards
│
├── start_all.bat                    # 1-Click launcher for both Backend & Frontend
├── start_backend.bat                # 1-Click launcher for Backend only
├── start_frontend.bat               # 1-Click launcher for Frontend only
└── README.md
```

---

## 🚀 Quick Start Guide (Local Execution)

### Prerequisites
* **Python 3.11+** installed (`uv` or `pip`)
* **Node.js 18+** & **npm** installed

---

### Option A: 1-Click Launch (Windows)
Double-click `start_all.bat` from the root directory. Both services will automatically launch in separate terminal windows!

---

### Option B: Manual Terminal Launch

#### Step 1: Start the Backend API (FastAPI)
```bash
cd apps/backend
uv run uvicorn findna.main:build_application --factory --host 127.0.0.1 --port 8000 --reload
```
* Backend API: `http://localhost:8000`
* Interactive OpenAPI Swagger: `http://localhost:8000/docs`
* Health Check: `http://localhost:8000/api/v1/health`

#### Step 2: Start the Frontend Application (Next.js)
Open a second terminal window:
```bash
cd apps/frontend
npm run dev
```
* Client Web Application: `http://localhost:3000`
* Gamified Assessment Arena: `http://localhost:3000/assessment`
* Financial DNA Radar: `http://localhost:3000/dna`
* RM Intelligence Dashboard: `http://localhost:3000/rm-dashboard`

---

## 🧪 Running Automated Tests

### Backend Test Suite
```bash
cd apps/backend
uv run pytest -v --cov=findna
```
*(45/45 tests passing with 91% code coverage)*

### Frontend Typecheck & Build
```bash
cd apps/frontend
npm run typecheck
npm run build
```
*(0 TypeScript errors, 11/11 Next.js routes compiled successfully)*

---

## 🔒 Security & Privacy

* **Zero Hardcoded Credentials:** All secrets and API keys are strictly configured via environment variables (`.env`).
* **Input Validation:** All incoming payloads are strictly sanitized and validated using Pydantic v2.
* **SQL Injection Defenses:** Parameterized queries via SQLAlchemy async ORM.
* **Standard Error Handling:** Full adherence to RFC 7807 Problem Details with correlation ID tracing.
