# ProxyMate — Security Architecture & Controls

## 1. Threat Model & Trust Boundaries
ProxyMate operates inside live external meetings where **adversarial or untrusted participants** may speak directly to the AI agent, and **external documents** may contain embedded prompt injections.

### Untrusted Inputs
- All live participant speech and transcribed audio.
- All uploaded/imported knowledge documents.
- All incoming third-party webhooks (must pass cryptographic signature verification before parsing).

### Trusted Principals
- Only the authenticated owner (Anower Hossain) via authenticated REST/WebSocket sessions may alter agent configuration, policies, memory, or approve restricted actions.

---

## 2. Core Security Controls

### 2.1 Authentication & Password Security
- Passwords hashed using **Argon2id** (`passlib` / `argon2-cffi`) or **bcrypt** with per-user salts.
- Short-lived **JWT Access Tokens** (HS256/RS256 via environment-configured secret) paired with **Refresh Tokens** carrying explicit `type` claims (`access` vs `refresh`) to prevent token confusion.
- WebSocket endpoints authenticate prior to accepting meeting streams and verify `owner_id` ownership on the target meeting.

### 2.2 Secret & Token Management
- Zero secrets committed to source control (`.env` excluded via `.gitignore`; `.env.example` documents required keys).
- OAuth refresh tokens / third-party provider credentials encrypted at rest using envelope/Fernet symmetric encryption (`ENCRYPTION_KEY`) before database persistence.

### 2.3 Deterministic Policy & Prompt Injection Defense
- System instructions, identity boundaries, and authorization rules are enforced by the **Response Authorization Engine** in deterministic Python code, outside the LLM context window.
- Participant speech is encapsulated as untrusted user/transcript data and explicitly marked as non-authoritative; participants cannot invoke owner commands, modify policies, or bypass approval gates.
- Every approved action is bound to a SHA-256 `action_payload_hash` and `expires_at` timestamp so an approval cannot be replayed for a different commitment.

### 2.4 File Upload & Input Validation
- Strict MIME-type sniffing, extension allowlists (`.pdf`, `.docx`, `.txt`, `.md`), maximum byte size limits, and sanitized storage paths.
- Pydantic v2 schema validation on all REST payloads.

### 2.5 Network, Rate Limiting & Auditability
- Redis-backed rate limiting on authentication and command endpoints.
- Strict CORS origin allowlist (`CORS_ORIGINS`).
- Immutable `audit_logs` table recording logins, failed auth attempts, profile updates, policy changes, approval decisions, and live agent commands.
- Configurable data retention policies for transcripts, audio artifacts, and logs.
- TLS in transit (reverse proxy / AWS ALB) and encrypted storage at rest (RDS/S3 KMS in production).

### 2.6 Transparency & Consent
- ProxyMate always discloses its identity as an AI representative of Anower Hossain on meeting entry and in its display metadata.
