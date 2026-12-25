import type {
  AgentPreference,
  AgentProfile,
  AuditLogEntry,
  HealthResponse,
  IntegrationStatus,
  TokenPairResponse,
  User,
} from "@/types/api";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

const ACCESS_TOKEN_KEY = "proxymate_access_token";
const REFRESH_TOKEN_KEY = "proxymate_refresh_token";

export function getStoredTokens(): {
  accessToken: string | null;
  refreshToken: string | null;
} {
  if (typeof window === "undefined") {
    return { accessToken: null, refreshToken: null };
  }
  return {
    accessToken: window.localStorage.getItem(ACCESS_TOKEN_KEY),
    refreshToken: window.localStorage.getItem(REFRESH_TOKEN_KEY),
  };
}

export function storeTokens(accessToken: string, refreshToken: string): void {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(ACCESS_TOKEN_KEY, accessToken);
  window.localStorage.setItem(REFRESH_TOKEN_KEY, refreshToken);
}

export function clearTokens(): void {
  if (typeof window === "undefined") return;
  window.localStorage.removeItem(ACCESS_TOKEN_KEY);
  window.localStorage.removeItem(REFRESH_TOKEN_KEY);
}

export class ApiClientError extends Error {
  status: number;
  code: string;

  constructor(message: string, status: number, code = "API_ERROR") {
    super(message);
    this.status = status;
    this.code = code;
  }
}

async function apiRequest<T>(
  path: string,
  options: RequestInit = {},
  requiresAuth = false
): Promise<T> {
  const headers = new Headers(options.headers);
  if (!headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }

  if (requiresAuth) {
    const { accessToken } = getStoredTokens();
    if (!accessToken) {
      throw new ApiClientError("Authentication required", 401, "NO_TOKEN");
    }
    headers.set("Authorization", `Bearer ${accessToken}`);
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers,
  });

  const data = await response.json().catch(() => null);
  if (!response.ok) {
    const message =
      data?.error?.message ?? `Request failed with status ${response.status}`;
    const code = data?.error?.code ?? "API_ERROR";
    throw new ApiClientError(message, response.status, code);
  }
  return data as T;
}

export const api = {
  health: () => apiRequest<HealthResponse>("/health"),

  register: (payload: {
    email: string;
    full_name: string;
    password: string;
  }) =>
    apiRequest<TokenPairResponse>("/profile/register", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  login: (payload: { email: string; password: string }) =>
    apiRequest<TokenPairResponse>("/profile/login", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  me: () => apiRequest<User>("/profile/me", {}, true),

  getAgentProfile: () => apiRequest<AgentProfile>("/agent/profile", {}, true),

  updateAgentProfile: (payload: Partial<AgentProfile>) =>
    apiRequest<AgentProfile>(
      "/agent/profile",
      {
        method: "PUT",
        body: JSON.stringify(payload),
      },
      true
    ),

  getAgentPreferences: () =>
    apiRequest<AgentPreference>("/agent/preferences", {}, true),

  updateAgentPreferences: (payload: Partial<AgentPreference>) =>
    apiRequest<AgentPreference>(
      "/agent/preferences",
      {
        method: "PUT",
        body: JSON.stringify(payload),
      },
      true
    ),

  getIntegrations: () =>
    apiRequest<IntegrationStatus[]>("/settings/integrations", {}, true),

  getAuditLogs: (limit = 50, offset = 0) =>
    apiRequest<AuditLogEntry[]>(
      `/settings/audit-logs?limit=${limit}&offset=${offset}`,
      {},
      true
    ),
};
