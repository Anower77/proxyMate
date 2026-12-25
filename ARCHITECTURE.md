# ProxyMate — System Architecture

## 1. Architectural Style & Decision Record

### Decision 1: Modular Monolith over Microservices
ProxyMate is built initially as a **modular monolith** in Python 3.12+ (FastAPI + Celery workers) paired with a Next.js TypeScript frontend.
- **Why:** Single-user initial footprint, shared transactional integrity across approvals/audit logs/memory/RAG in PostgreSQL, lower operational overhead, and rapid iteration without distributed RPC failures.
- **Boundary Discipline:** Each of the 21 domain modules communicates through well-defined Python service interfaces and Pydantic contracts rather than direct cross-module table mutations, allowing future extraction of high-throughput media workers if needed.

### Decision 2: Provider-Independent Meeting & AI Interfaces
Domain intelligence **must not** import Recall.ai or OpenAI transport specifics directly.
- `MeetingProvider` abstract interface decouples meeting lifecycle, live audio streams, speaker events, and audio injection from any specific bot vendor.
- Google Meet's Developer Preview Media API is scheduled for discontinuation on **January 15, 2027**; therefore, ProxyMate uses an adapter layer targeting validated external meeting-media providers (starting with Recall.ai as the initial candidate adapter).

### Decision 3: Independent Deterministic Policy Engine
Authorization cannot rely solely on LLM system prompts, which are vulnerable to participant prompt injection.
- A deterministic `ResponseAuthorizationEngine` evaluates intent, risk classification, topic sensitivity, and policy rules *before* any spoken output is emitted, routing restricted actions to the owner's `ApprovalRequest` queue.

---

## 2. Final Repository Structure

```text
proxyMate/
├── README.md
├── PRD.md
├── ARCHITECTURE.md
├── DATABASE.md
├── API.md
├── SECURITY.md
├── ROADMAP.md
├── docker-compose.yml
├── .env.example
├── .gitignore
├── instruction/
│   └── p1.md
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                  # FastAPI entrypoint, lifespan, routers
│   │   ├── core/                    # Config, security, DB, Redis, logging, rate limits
│   │   ├── db/                      # SQLAlchemy Base, async/sync sessions, mixins
│   │   ├── models/                  # Relational ORM models (23-table target schema)
│   │   ├── api/
│   │   │   └── v1/                  # Versioned REST & WebSocket routers
│   │   ├── modules/                 # 21 Modular Monolith domain modules
│   │   │   ├── identity/            # 1. Identity Management
│   │   │   ├── agent_config/        # 2. Agent Configuration
│   │   │   ├── knowledge/           # 3. Knowledge Mgmt, 4. Doc Processing, 5. Vector Search
│   │   │   ├── meetings/            # 6. Meeting Mgmt, 7. Google Meet Adapter, 8. Audio, 9. STT, 10. TTS
│   │   │   ├── intelligence/        # 11. AI Engine, 12. Context, 13. RAG, 14. Authz Policy, 15. Approvals
│   │   │   ├── dashboard_ws/        # 16. Real-time Dashboard WebSocket Hub
│   │   │   ├── reports/             # 17. Transcription, 18. Report Generation
│   │   │   ├── memory/              # 19. Long-term Memory, 20. Feedback & Evaluation
│   │   │   └── audit/               # 21. Audit Logging
│   │   └── workers/                 # Celery worker configuration & async tasks
│   └── tests/
│       ├── conftest.py
│       ├── unit/
│       └── integration/
└── frontend/
    ├── Dockerfile
    ├── package.json
    ├── tsconfig.json
    ├── next.config.ts
    └── src/
        ├── app/                     # Next.js App Router pages (11 dashboard routes + auth)
        ├── components/              # Reusable UI, navigation shell, live controls
        ├── lib/                     # API client, auth store, WebSocket manager
        └── types/                   # Shared TypeScript domain contracts
```

---

## 3. Mapping the 21 Required Modules

| # | Module | Package Location | Responsibility |
|---|---|---|---|
| 1 | Identity Management | `modules/identity` | User accounts, authentication, JWT tokens, ownership |
| 2 | Agent Configuration | `modules/agent_config` | ProxyMate & Anower profile, tone, communication rules |
| 3 | Knowledge Management | `modules/knowledge` | Sources, namespaces, approval status, visibility |
| 4 | Document Processing | `modules/knowledge/processing` | PDF/DOCX/TXT/MD extraction, normalization, chunking |
| 5 | Vector Search | `modules/knowledge/search` | pgvector cosine + full-text hybrid search & reranking |
| 6 | Meeting Management | `modules/meetings` | Meeting scheduling, state machine, participants |
| 7 | Google Meet Integration | `modules/meetings/providers` | `MeetingProvider` interface & Recall.ai adapter |
| 8 | Real-time Audio Processing | `modules/meetings/audio` | PCM framing, VAD, barge-in, audio buffers |
| 9 | Speech-to-Text | `modules/meetings/stt` | Streaming transcription & speaker attribution |
| 10 | Text-to-Speech | `modules/meetings/tts` | Streaming voice synthesis / OpenAI Realtime voice |
| 11 | AI Intelligence Engine | `modules/intelligence` | Turn-taking, intent/question detection, response drafting |
| 12 | Conversation Context Manager | `modules/intelligence/context` | Sliding window, topic tracking, deduplication |
| 13 | RAG Engine | `modules/intelligence/rag` | Query rewriting, evidence binding, citation checks |
| 14 | Response Authorization Engine | `modules/intelligence/policy` | Deterministic Allow / Require-Approval / Deny evaluator |
| 15 | Approval Management | `modules/intelligence/approvals` | Expiring owner approvals bound to exact actions |
| 16 | Real-time Dashboard | `modules/dashboard_ws` | Authenticated WebSocket event bus & owner commands |
| 17 | Meeting Transcription | `modules/reports/transcripts` | Persistent transcript segment storage & timestamps |
| 18 | Meeting Report Generation | `modules/reports/generator` | Celery-backed 17-section structured meeting reports |
| 19 | Long-term Memory | `modules/memory` | Semantic, Episodic, Procedural memory + versioning |
| 20 | Feedback and Evaluation | `modules/memory/evaluation` | Owner feedback, hallucination/eval datasets |
| 21 | Audit Logging | `modules/audit` | Immutable audit trail across auth, policy, commands |

---

## 4. High-Level Data & Control Flow

```text
[Google Meet]
     │  (audio + speaker events via MeetingProvider adapter)
     ▼
[Audio / STT Pipeline] ──► [Transcript Segments (PostgreSQL)] ──► [WebSocket Hub] ──► [Live Dashboard]
     │                                                                                      │
     ▼                                                                           (Owner Commands / Approvals)
[Intelligence Engine] ◄──► [RAG Engine (pgvector + FTS)]                                    │
     │                                                                                      ▼
     ▼                                                                           [Approval Manager]
[Response Authorization Engine] ──(Requires Approval)───────────────────────────────────────┘
     │ (Allowed & Validated)
     ▼
[TTS / Realtime Voice] ──► [MeetingProvider Audio Output] ──► [Google Meet]
```

---

## 5. Deployment Topology (Local & AWS-Compatible)
- **Local Development:** Docker Compose orchestrates `postgres` (`pgvector/pgvector:pg16`), `redis` (`redis:7-alpine`), `backend` (FastAPI/Uvicorn), `worker` (Celery), and `frontend` (Next.js).
- **AWS Target Architecture:** ECS Fargate (API, Media Session Worker, Celery Worker, Next.js SSR), RDS PostgreSQL with `pgvector`, ElastiCache Redis, S3 (encrypted document & audio artifacts), Secrets Manager, and CloudWatch/ALB TLS termination.
