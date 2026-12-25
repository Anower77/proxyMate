export interface User {
  id: string;
  email: string;
  full_name: string;
  role: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface TokenPairResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user: User;
}

export interface AgentProfile {
  id: string;
  owner_id: string;
  agent_name: string;
  represented_person_name: string;
  headline: string;
  professional_background: string;
  work_experience: Array<Record<string, unknown>>;
  technical_skills: string[];
  projects_summary: Array<Record<string, unknown>>;
  architecture_knowledge: string;
  communication_style: string;
  professional_opinions: string;
  disclosure_statement: string;
  is_default: boolean;
  created_at: string;
  updated_at: string;
}

export interface AgentPreference {
  id: string;
  owner_id: string;
  tone: string;
  conciseness_level: string;
  min_confidence_threshold: number;
  silence_wait_ms: number;
  auto_disclose_identity: boolean;
  require_approval_for_commitments: boolean;
  custom_directives: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface IntegrationStatus {
  provider: string;
  configured: boolean;
  phase: string;
  notes: string;
}

export interface AuditLogEntry {
  id: string;
  user_id: string | null;
  actor_type: string;
  action: string;
  resource_type: string;
  resource_id: string | null;
  ip_address: string | null;
  details: Record<string, unknown>;
  created_at: string;
}

export interface HealthResponse {
  status: string;
  service: string;
  dependencies: {
    postgres: string;
    redis: string;
  };
}
