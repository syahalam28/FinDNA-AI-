# ⚙️ FinDNA AI — Backend API & Psychometrics Engine

The backend service for **FinDNA AI** is built on **Python 3.11+**, **FastAPI**, **Pydantic v2**, and **SQLAlchemy 2.0 (Async)**. It provides high-performance asynchronous API endpoints for real-time behavioral telemetry ingestion, mathematical psychometric computation, multi-agent AI synthesis, and SSE streaming.

---

## 🏗️ Architecture & Vertical Slices

The backend is organized by vertical feature slices:

```
apps/backend/src/findna/
├── features/
│   ├── assessment/       # Assessment session lifecycle & micro-telemetry ingest
│   ├── agents/           # 5-Agent multi-agent pipeline (Observer, Analysis, DNA, Rec, Coach)
│   ├── psychometrics/    # Pure mathematical engines (Prospect theory, Mazur discounting, etc.)
│   ├── dna/              # Financial DNA profile retrieval & radar vectors
│   ├── recommendations/  # CIMB product catalog matchmaking & suitability engine
│   ├── coach/            # Server-Sent Events (SSE) AI Financial Coach streaming
│   ├── rm/               # Relationship Manager roster, filters, & AI briefing pack
│   └── health/           # System health, database probe, and readiness endpoints
│
├── platform/             # Core platform infrastructure
│   ├── config.py         # Pydantic-Settings environment configuration
│   ├── database.py       # SQLAlchemy async engine & session factory
│   ├── middleware.py     # Correlation ID injection & timing headers
│   └── server.py         # FastAPI application shell & RFC 7807 error handlers
│
└── main.py               # Dependency injection container & ASGI entry point
```

---

## ⚙️ Configuration & Environment Variables

Copy the example environment configuration:
```bash
cp .env.example .env
```

Key environment variables:
| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `FinDNA AI Backend` | Service name |
| `ENVIRONMENT` | `development` | `development`, `staging`, or `production` |
| `HOST` | `0.0.0.0` | Bind host |
| `PORT` | `8000` | Bind port |
| `DATABASE_URL` | `sqlite+aiosqlite:///:memory:` | SQLAlchemy Async DB connection URI |
| `LLM_API_KEY` | *(empty)* | Optional Gemini API key (fallback engines used if empty) |
| `LLM_MODEL` | `gemini-1.5-pro` | LLM model name |
| `SECRET_KEY` | *(dev key)* | Application secret for token signing |

---

## 🚀 Running the Backend

### Local Development Server
```bash
uv run uvicorn findna.main:build_application --factory --host 127.0.0.1 --port 8000 --reload
```

* **Base URL:** `http://localhost:8000`
* **Interactive OpenAPI (Swagger):** `http://localhost:8000/docs`
* **Alternative API Docs (ReDoc):** `http://localhost:8000/redoc`
* **Health Check:** `http://localhost:8000/api/v1/health`

---

## 🧪 Testing & Code Quality

### Run Pytest Test Suite
```bash
uv run pytest -v --cov=findna
```

### Static Analysis & Linting
```bash
uv run ruff check .
uv run ruff format --check .
```
