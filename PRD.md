# ProxyMate — Product Requirements Document (PRD)

## 1. Product Vision & Overview

**Product Name:** ProxyMate  
**Product Type:** Personal AI Meeting Representative  
**Initial Platform:** Google Meet  
**Initial Target User:** Single user — **Anower Hossain** (designed with multi-tenant ownership isolation in schema and auth for future expansion)

ProxyMate is a real-time AI meeting representative—not a passive transcription tool or generic chatbot. It joins Google Meet sessions as a visibly identified AI representative on behalf of Anower Hossain, listens to live multi-speaker audio, maintains conversation context, retrieves grounded facts from a personal/professional knowledge base, enforces strict authorization and human-in-the-loop approval rules, speaks naturally via real-time voice synthesis, and produces structured post-meeting intelligence and curated memory updates.

### Core Principle: Radical Honesty & Explicit Representation
- ProxyMate **must always identify itself as an AI representative** of Anower Hossain.
- It **must never** impersonate Anower, fabricate experience or project details, reveal private credentials, or enter into unauthorized commitments (deadlines, scope ownership, salary negotiation, legal/financial contracts).

---

## 2. User Personas & Use Cases

| Persona | Role | Key Needs |
|---|---|---|
| **Owner (Anower Hossain)** | Represented Principal | Configure identity/knowledge, monitor live meetings, grant/deny high-risk approvals in real time, interrupt/mute/instruct the agent, review reports, curate long-term memory. |
| **Meeting Participant** | Colleague / Client / Interviewer | Interact naturally with an identified AI representative, receive concise evidence-backed technical answers, get transparent escalation when owner approval is required. |

---

## 3. Functional Requirements

### 3.1 Identity & Agent Configuration
- Configurable profile for **ProxyMate** representing **Anower Hossain** (background, experience, skills, projects, architecture knowledge, communication style, preferences, approved personal knowledge).
- Communication style: professional, natural, concise, technically accurate, confident when grounded in evidence, transparent when knowledge is missing.

### 3.2 Knowledge Management & RAG Pipeline
- Supported ingestion formats: PDF, DOCX, TXT, Markdown, manually written notes, project docs, and approved meeting reports.
- Pipeline: `Upload → Text Extraction → Normalization → Chunking → Metadata Extraction → Embedding Generation → PostgreSQL (pgvector) → Hybrid Retrieval (Vector + Full-Text) → Reranking → Context Injection`.
- Namespaces: `Personal`, `Professional`, `Technical`, `Projects`, `Preferences`, `Meeting History`, `Decisions`, `Procedures`.
- Metadata, versioning, approval status, document-level visibility/access filtering, and mandatory evidence citations for factual responses.
- Conversations do not automatically become permanent knowledge without review.

### 3.3 Real-Time Meeting Integration
- Provider-independent `MeetingProvider` interface; initial adapter targets Google Meet via a validated third-party media provider (initial candidate: Recall.ai).
- **Important Platform Constraint:** Google Meet's Developer Preview Media API is scheduled for discontinuation on **January 15, 2027**. The core system will **not** be coupled to that deprecated API.
- Capabilities: bot creation, joining, status detection, live participant audio & speaker events, transcript events, synthesized audio output, participant tracking, completion detection, leave, reconnects, and error recovery.

### 3.4 Real-Time Intelligence & Turn-Taking
- Pipeline: `Meeting Audio → STT → Speaker ID → Context Window → Intent & Question Detection → RAG Retrieval → Response Generation → Evidence Validation → Authorization Policy → TTS → Meeting Audio Output`.
- Distinguish: questions directed to ProxyMate vs. questions directed to Anower vs. general chatter vs. commitment requests vs. sensitive topics.
- Intelligent turn-taking: silence detection, barge-in / interruption handling, response cancellation, duplicate question suppression, and owner-directed overrides.

### 3.5 Permission & Approval Engine (Independent of LLM Prompts)
- Deterministic policy engine enforcing:
  - **Allowed:** Documented technical experience, documented projects, known architecture, general technical questions, approved documentation.
  - **Approval Required:** Accepting deadlines, taking project ownership, delivery commitments, compensation negotiation, new responsibilities, non-public project info.
  - **Prohibited:** Credentials/passwords, private PII, impersonating Anower, unauthorized legal/financial commitments.
- Approval workflow binds owner decision (`approved`/`rejected`) to the exact meeting ID, request details, proposed response, risk level, and expiration timestamp.

### 3.6 Live Control Dashboard
11 required views:
1. Overview
2. Meetings
3. Live Meeting (status, participants, live transcript, active topic, agent state, responses, pending approvals, audio activity + controls: Join, Leave, Pause, Resume, Mute output, Stop speaking, Send instruction, Approve/Reject)
4. Knowledge Base
5. Documents
6. Memory
7. Agent Configuration
8. Permissions
9. Approval Requests
10. Meeting Reports
11. Settings

### 3.7 Post-Meeting Intelligence & Memory Architecture
- Asynchronous report generation (17 sections: Overview, Executive Summary, Participants, Detailed Discussion, Main Topics, Questions Asked to Anower, ProxyMate Responses, Decisions, Action Items, Assigned Responsibilities, Deadlines, Commitments, Unresolved Questions, Risks/Blockers, Knowledge Gaps, Suggested Follow-ups, Proposed Memory Updates).
- Distinguish agreed decisions vs. suggestions vs. discussions vs. rejected proposals vs. pending decisions, backed by transcript evidence and timestamps.
- Three memory tiers (`Semantic`, `Episodic`, `Procedural`) with `Extraction → Validation → Conflict Detection → Owner Review → Approval → Persistent Storage` and version history.

---

## 4. Non-Functional Requirements
- **Architecture:** Modular monolith (21 bounded modules) with strict interface/adapter boundaries.
- **Security:** Argon2/bcrypt password hashing, JWT auth, WebSocket auth, OAuth token encryption, webhook signature verification, rate limiting, prompt-injection defense (participant speech & retrieved docs treated as untrusted), audit logging.
- **Observability & Cost Tracking:** Per-meeting API/token/media cost tracking (`meeting_costs`), structured logging, audit trail (`audit_logs`).
- **Testing & Verification:** Automated unit, integration, and evaluation tests (hallucination, unauthorized commitment, barge-in, failure recovery); no external integration marked complete without live validation.
