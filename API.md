# ProxyMate — API Specification

## 1. Conventions
- **Base Prefix:** `/api/v1`
- **Authentication:** Bearer JWT (`Authorization: Bearer <access_token>`) for REST; token query/subprotocol handshake for WebSockets.
- **Validation:** Strict Pydantic v2 schemas (`extra="forbid"` on request payloads where appropriate).
- **Standard Error Envelope:**
  ```json
  {
    "error": {
      "code": "VALIDATION_ERROR",
      "message": "Human-readable description",
      "details": {}
    }
  }
  ```
- **Interactive Docs:** OpenAPI 3.1 at `/docs` and `/redoc` (configurable per environment).

---

## 2. Domain Endpoints (Implemented in Phase 1 vs. Planned)

### System Health
| Method | Path | Status | Description |
|---|---|---|---|
| `GET` | `/api/v1/health` | **Implemented** | Service liveness + PostgreSQL & Redis readiness check |

### Identity & Profile (`/api/v1/profile`)
| Method | Path | Status | Description |
|---|---|---|---|
| `POST` | `/api/v1/profile/register` | **Implemented** | Register initial user account (hashes password, creates default ProxyMate profile & preferences) |
| `POST` | `/api/v1/profile/login` | **Implemented** | Authenticate user and issue access + refresh JWT pair |
| `POST` | `/api/v1/profile/refresh` | **Implemented** | Rotate/refresh access token |
| `GET` | `/api/v1/profile/me` | **Implemented** | Fetch authenticated user profile |
| `PATCH` | `/api/v1/profile/me` | **Implemented** | Update user display details |

### Agent Configuration (`/api/v1/agent`)
| Method | Path | Status | Description |
|---|---|---|---|
| `GET` | `/api/v1/agent/profile` | **Implemented** | Fetch active ProxyMate identity & Anower Hossain representation profile |
| `PUT` | `/api/v1/agent/profile` | **Implemented** | Update professional background, skills, projects, and disclosure text |
| `GET` | `/api/v1/agent/preferences` | **Implemented** | Fetch communication and escalation preferences |
| `PUT` | `/api/v1/agent/preferences` | **Implemented** | Update communication style and threshold preferences |

### Knowledge Management (`/api/v1/knowledge`) — *Phase 3*
- `POST /api/v1/knowledge/documents` — Upload PDF/DOCX/TXT/MD or create manual note
- `GET /api/v1/knowledge/documents` — List/filter by namespace, status, visibility
- `GET /api/v1/knowledge/documents/{id}` — Inspect document & chunk metadata
- `PATCH /api/v1/knowledge/documents/{id}` — Approve, change visibility, or archive
- `POST /api/v1/knowledge/search` — Hybrid retrieval test endpoint with rerank scores

### Meetings & Live Controls (`/api/v1/meetings`) — *Phase 4–6*
- `POST /api/v1/meetings` — Create meeting & configure join settings
- `GET /api/v1/meetings` — List meetings & statuses
- `GET /api/v1/meetings/{id}` — Meeting details, participants, costs
- `POST /api/v1/meetings/{id}/join` — Dispatch meeting bot via `MeetingProvider`
- `POST /api/v1/meetings/{id}/leave` — Disconnect bot gracefully
- `POST /api/v1/meetings/{id}/commands` — Issue live command (`pause`, `resume`, `mute`, `stop_speaking`, `instruct`)
- `GET /api/v1/meetings/{id}/transcript` — Retrieve ordered transcript segments

### Permissions & Approvals (`/api/v1/approvals`) — *Phase 7*
- `GET /api/v1/approvals` — List pending/historical approval requests
- `POST /api/v1/approvals/{id}/decision` — Approve or reject exact bound action
- `GET /api/v1/approvals/policies` / `PUT /api/v1/approvals/policies/{id}` — Manage deterministic policy rules

### Reports (`/api/v1/reports`) — *Phase 9*
- `GET /api/v1/reports` — List generated meeting reports
- `GET /api/v1/reports/{meeting_id}` — Fetch 17-section structured report + evidence timestamps
- `POST /api/v1/reports/{meeting_id}/regenerate` — Enqueue async Celery report generation

### Memories & Feedback (`/api/v1/memories`) — *Phase 10*
- `GET /api/v1/memories` — Query Semantic, Episodic, and Procedural memories
- `POST /api/v1/memories/{id}/review` — Approve/edit/reject proposed memory update
- `GET /api/v1/memories/{id}/versions` — Inspect immutable memory version history
- `POST /api/v1/memories/feedback` — Submit owner evaluation feedback

### Settings & Audit (`/api/v1/settings`)
| Method | Path | Status | Description |
|---|---|---|---|
| `GET` | `/api/v1/settings/audit-logs` | **Implemented** | Paginated owner audit log viewer |
| `GET` | `/api/v1/settings/integrations` | **Implemented** | Read-only status of configured external providers (OpenAI, Recall.ai) without exposing secrets |

---

## 3. WebSocket Interface (`/api/v1/ws/meetings/{meeting_id}`) — *Phase 5–8*
- **Auth:** Validated JWT during WebSocket upgrade (`Sec-WebSocket-Protocol` or short-lived WS ticket) + strict `meeting.owner_id == user.id` check.
- **Server → Client Events:** `meeting.status`, `participant.event`, `transcript.segment`, `agent.status`, `agent.response`, `approval.requested`, `audio.activity`.
- **Client → Server Commands:** `command.pause`, `command.resume`, `command.mute`, `command.stop_speaking`, `command.instruct`, `approval.decide`.
