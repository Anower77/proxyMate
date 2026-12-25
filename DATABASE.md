# ProxyMate — Database Design

## 1. Engine & Conventions
- **Database:** PostgreSQL 16 with `pgvector` extension (`vector` data type).
- **ORM & Migrations:** SQLAlchemy 2.0 (mapped classes with strict type hints) + Alembic.
- **Primary Keys:** UUIDv4 (`UUID(as_uuid=True)`) on all tables.
- **Timestamps:** Timezone-aware UTC `created_at` and `updated_at` columns.
- **Multi-User Readiness:** Every user-owned domain entity carries `owner_id` (foreign key to `users.id`) so strict ownership checks apply from day one and multi-tenancy requires no schema redesign.
- **JSONB Usage:** Reserved for flexible, non-relational metadata, structured report sections, policy rule parameters, and audit diff payloads.

---

## 2. Schema Inventory (23 Target Tables)

### Phase 1–2 Implemented Core Tables
1. **`users`**: Account identity, email, full_name, hashed_password, is_active, is_superuser, role.
2. **`agent_profiles`**: Per-user AI representative identity (`agent_name` e.g. ProxyMate, `represented_person_name` e.g. Anower Hossain, `headline`, `professional_background`, `work_experience` JSONB, `technical_skills` JSONB, `projects_summary` JSONB, `architecture_knowledge`, `communication_style`, `disclosure_statement`, `is_default`).
3. **`agent_preferences`**: Communication tone, conciseness level, response latency bounds, confidence threshold, auto-join rules, escalation defaults, custom behavioral directives (`JSONB`).
4. **`audit_logs`**: `id`, `user_id`, `actor_type` (`user` | `agent` | `system`), `action`, `resource_type`, `resource_id`, `meeting_id`, `ip_address`, `metadata` (`JSONB`), `created_at`.

### Phase 3–10 Planned Domain Tables (Schema Specification)
5. **`permission_policies`**: Deterministic authorization rules (`owner_id`, `name`, `category` [`allowed` | `approval_required` | `prohibited`], `rule_type`, `conditions` JSONB, `risk_level`, `is_active`, `priority`).
6. **`knowledge_sources`**: Logical ingestion sources (`owner_id`, `name`, `source_type`, `namespace` [`personal` | `professional` | `technical` | `projects` | `preferences` | `meeting_history` | `decisions` | `procedures`], `config` JSONB).
7. **`knowledge_documents`**: Uploaded/authored documents (`owner_id`, `source_id`, `title`, `namespace`, `file_path`, `mime_type`, `checksum_sha256`, `version`, `approval_status`, `visibility`, `extracted_metadata` JSONB).
8. **`knowledge_chunks`**: Chunked text & embeddings (`document_id`, `owner_id`, `chunk_index`, `content`, `token_count`, `embedding` `vector(1536)`, `search_tsv` `tsvector`, `metadata` JSONB). Indexes: HNSW on `embedding`, GIN on `search_tsv`.
9. **`meetings`**: Scheduled/ad-hoc meetings (`owner_id`, `title`, `platform` [`google_meet`], `meeting_url`, `external_meeting_id`, `status`, `scheduled_start`, `scheduled_end`, `consent_disclosed`, `metadata` JSONB).
10. **`meeting_sessions`**: Individual bot connection attempts/sessions (`meeting_id`, `provider_name`, `provider_bot_id`, `status`, `started_at`, `ended_at`, `disconnect_reason`, `health_metrics` JSONB).
11. **`meeting_participants`**: Participants per session (`meeting_id`, `session_id`, `external_participant_id`, `display_name`, `email`, `role`, `joined_at`, `left_at`).
12. **`transcript_segments`**: Ordered speech segments (`meeting_id`, `session_id`, `participant_id`, `speaker_name`, `sequence_no`, `start_ms`, `end_ms`, `text`, `confidence`, `is_final`, `addressed_to`).
13. **`agent_responses`**: Spoken/drafted agent turns (`meeting_id`, `session_id`, `trigger_segment_id`, `intent`, `draft_text`, `final_text`, `authorization_status`, `spoken_status`, `latency_ms`, `interrupted`).
14. **`response_evidence`**: Grounding links (`response_id`, `chunk_id`, `memory_id`, `relevance_score`, `citation_excerpt`).
15. **`approval_requests`**: Expiring human-in-the-loop gates (`owner_id`, `meeting_id`, `response_id`, `action_type`, `request_details`, `proposed_response`, `action_payload_hash`, `risk_level`, `status` [`pending` | `approved` | `rejected` | `expired`], `expires_at`, `decided_at`, `decision_note`).
16. **`agent_commands`**: Live owner control commands (`owner_id`, `meeting_id`, `command_type` [`join` | `leave` | `pause` | `resume` | `mute` | `unmute` | `stop_speaking` | `instruct`], `payload` JSONB, `status`, `executed_at`).
17. **`meeting_decisions`**: Extracted decisions (`meeting_id`, `classification` [`explicitly_agreed` | `suggestion` | `discussion` | `rejected_proposal` | `pending_decision`], `summary`, `evidence_segment_id`, `timestamp_ms`).
18. **`action_items`**: Responsibilities & deadlines (`meeting_id`, `title`, `assignee_name`, `due_date`, `commitment_status`, `evidence_segment_id`, `timestamp_ms`).
19. **`meeting_reports`**: 17-section structured reports (`meeting_id`, `owner_id`, `status`, `sections` JSONB, `markdown_body`, `generated_at`).
20. **`memories`**: Long-term memory records (`owner_id`, `memory_type` [`semantic` | `episodic` | `procedural`], `namespace`, `title`, `content`, `embedding` `vector(1536)`, `status` [`proposed` | `approved` | `archived`], `confidence`, `current_version`).
21. **`memory_versions`**: Immutable version history (`memory_id`, `version_number`, `previous_content`, `new_content`, `change_reason`, `source_meeting_id`, `approved_by`, `created_at`).
22. **`user_feedback`**: Owner ratings & corrections on responses/reports/memories (`owner_id`, `target_type`, `target_id`, `rating`, `correction_text`, `tags` JSONB).
23. **`meeting_costs`**: Cost attribution per meeting (`meeting_id`, `owner_id`, `provider_media_usd`, `stt_usd`, `tts_usd`, `llm_usd`, `embedding_usd`, `total_usd`, `usage_breakdown` JSONB).

---

## 3. Indexing & Integrity Strategy
- Unique constraints: `users.email`, `(document_id, chunk_index)`, `(memory_id, version_number)`.
- Composite indexes on `(owner_id, created_at DESC)`, `(meeting_id, sequence_no)`, `(status, expires_at)` for fast pending-approval polling.
- Foreign keys enforce `ON DELETE CASCADE` only on tightly owned child records (e.g., `knowledge_chunks -> knowledge_documents`, `memory_versions -> memories`) and `ON DELETE RESTRICT` or `SET NULL` on audit/cost/history links so accountability records are never silently lost.
