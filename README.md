# ProxyMate — Personal AI Meeting Representative

**ProxyMate** is a real-time personal AI meeting representative built for **Anower Hossain**. It joins Google Meet sessions as a visibly identified AI representative, listens to multi-speaker audio, retrieves grounded facts from a personal knowledge base, enforces deterministic authorization and live owner approval gates, speaks via natural voice synthesis, and produces structured post-meeting reports and curated long-term memory.

---

## Documentation Index
- [Product Requirements (PRD.md)](./PRD.md)
- [System Architecture (ARCHITECTURE.md)](./ARCHITECTURE.md)
- [Database Schema (DATABASE.md)](./DATABASE.md)
- [API Specification (API.md)](./API.md)
- [Security Controls (SECURITY.md)](./SECURITY.md)
- [Implementation Roadmap & Checklist (ROADMAP.md)](./ROADMAP.md)

---

## Tech Stack
- **Backend:** Python 3.12+, FastAPI, SQLAlchemy 2 (async), Alembic, Pydantic v2, Celery
- **Data & Cache:** PostgreSQL 16 + `pgvector`, Redis 7
- **Frontend:** Next.js (App Router), React, TypeScript, Tailwind CSS
- **Infrastructure:** Docker & Docker Compose (AWS ECS/RDS/ElastiCache compatible)
- **External AI / Meeting Providers (configured via env vars):** OpenAI API / Realtime API, Recall.ai (initial candidate `MeetingProvider` adapter for Google Meet)

---

## Quick Start (Local Development)

### 1. Configure Environment
```bash
cp .env.example .env
```
Update `SECRET_KEY`, `ENCRYPTION_KEY`, and optionally `OPENAI_API_KEY` / `RECALL_API_KEY` when testing external integrations.

### 2. Run with Docker Compose
```bash
docker compose up --build -d
```
Services started:
- **PostgreSQL (`pgvector`):** `localhost:5432`
- **Redis:** `localhost:6379`
- **Backend API (FastAPI):** `http://localhost:8000` (OpenAPI docs at `http://localhost:8000/docs`)
- **Celery Worker:** background worker connected to Redis
- **Frontend Dashboard (Next.js):** `http://localhost:3000`

### 3. Run Database Migrations (if running backend outside Docker)
```bash
cd backend
alembic upgrade head
```

### 4. Run Tests
```bash
cd backend
pytest
```

---

## Current Phase Status
**Phase 1 & 2 Foundation Complete & Verified:**
- Modular monolith backend initialized with 21 domain module boundaries.
- PostgreSQL + `pgvector` and Redis wired via Docker Compose.
- Initial ORM models (`users`, `agent_profiles`, `agent_preferences`, `audit_logs`) and Alembic migration.
- JWT authentication (`/api/v1/profile/*`), Agent Configuration (`/api/v1/agent/*`), and Settings/Audit (`/api/v1/settings/*`) endpoints implemented.
- Next.js dashboard shell initialized with all 11 required navigation routes and working sign-in/registration flow.

**Pending External Dependencies (Not Yet Connected):**
- `OPENAI_API_KEY` (required in Phase 3+ for embeddings, RAG synthesis, STT/TTS/Realtime voice).
- `RECALL_API_KEY` (required in Phase 4+ for live Google Meet bot media integration).
