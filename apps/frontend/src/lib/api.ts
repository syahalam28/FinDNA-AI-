/**
 * Centralized Type-Safe API Client for FinDNA AI Backend.
 */
import {
  AssessmentStartRequest,
  AssessmentStartResponse,
  AssessmentSubmissionRequest,
  FinancialDNAResult,
  ProblemDetails,
  RMBriefPack,
  RMClientsListResponse,
  RecommendationsResponse,
  SystemHealthResponse,
  TelemetryEvent,
  TelemetryIngestResponse,
} from "@/types";

export class ApiClientError extends Error {
  public readonly problem: ProblemDetails;

  constructor(problem: ProblemDetails) {
    super(problem.detail || problem.title);
    this.name = "ApiClientError";
    this.problem = problem;
  }
}

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

function generateUUID(): string {
  if (typeof crypto !== "undefined" && crypto.randomUUID) {
    return crypto.randomUUID();
  }
  return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (c) => {
    const r = (Math.random() * 16) | 0;
    const v = c === "x" ? r : (r & 0x3) | 0x8;
    return v.toString(16);
  });
}

export async function apiClient<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<{ data: T; correlationId: string; responseTimeMs: number }> {
  const correlationId = options.headers
    ? ((options.headers as Record<string, string>)["X-Correlation-ID"] ?? generateUUID())
    : generateUUID();

  const url = endpoint.startsWith("http") ? endpoint : `${API_BASE_URL}${endpoint}`;

  const headers: HeadersInit = {
    "Content-Type": "application/json",
    "X-Correlation-ID": correlationId,
    "X-Client-Timestamp": new Date().toISOString(),
    ...options.headers,
  };

  const startTime = performance.now();
  let response: Response;
  try {
    response = await fetch(url, {
      ...options,
      headers,
    });
  } catch (err) {
    const problem: ProblemDetails = {
      type: "https://errors.cimb.findna.ai/v1/network-unreachable",
      title: "Backend Service Unreachable",
      status: 503,
      detail: `Unable to connect to FinDNA Backend API at ${url}. Please ensure the FastAPI backend is running on port 8000.`,
      instance: endpoint,
      code: "NETWORK_UNREACHABLE",
      correlation_id: correlationId,
      timestamp: new Date().toISOString(),
    };
    throw new ApiClientError(problem);
  }
  const responseTimeMs = performance.now() - startTime;

  const resCorrelationId = response.headers.get("X-Correlation-ID") || correlationId;

  if (!response.ok) {
    let problem: ProblemDetails;
    try {
      problem = await response.json();
    } catch {
      problem = {
        type: "https://errors.cimb.findna.ai/v1/network-error",
        title: response.statusText || "HTTP Error",
        status: response.status,
        detail: `Request to ${endpoint} failed with status ${response.status}`,
        instance: endpoint,
        code: `HTTP_${response.status}`,
        correlation_id: resCorrelationId,
        timestamp: new Date().toISOString(),
      };
    }
    throw new ApiClientError(problem);
  }

  const data = (await response.json()) as T;
  return { data, correlationId: resCorrelationId, responseTimeMs };
}

/* ==========================================================================
   FinDNA API Endpoints
   ========================================================================== */

/** POST /api/v1/assessment/start */
export async function startAssessment(
  request: AssessmentStartRequest
): Promise<AssessmentStartResponse> {
  const { data } = await apiClient<AssessmentStartResponse>("/api/v1/assessment/start", {
    method: "POST",
    body: JSON.stringify(request),
  });
  return data;
}

/** POST /api/v1/assessment/telemetry */
export async function sendTelemetry(
  event: TelemetryEvent
): Promise<TelemetryIngestResponse> {
  const { data } = await apiClient<TelemetryIngestResponse>("/api/v1/assessment/telemetry", {
    method: "POST",
    body: JSON.stringify({
      ...event,
      client_timestamp: event.client_timestamp || new Date().toISOString(),
    }),
  });
  return data;
}

/** POST /api/v1/assessment/submit */
export async function submitAssessment(
  request: AssessmentSubmissionRequest
): Promise<FinancialDNAResult> {
  const { data } = await apiClient<FinancialDNAResult>("/api/v1/assessment/submit", {
    method: "POST",
    body: JSON.stringify(request),
  });
  return data;
}

/** GET /api/v1/dna/{session_id} */
export async function getFinancialDNA(sessionId: string): Promise<FinancialDNAResult> {
  const { data } = await apiClient<FinancialDNAResult>(`/api/v1/dna/${encodeURIComponent(sessionId)}`, {
    method: "GET",
  });
  return data;
}

/** GET /api/v1/recommendations/{session_id} */
export async function getRecommendations(sessionId: string): Promise<RecommendationsResponse> {
  const { data } = await apiClient<RecommendationsResponse>(
    `/api/v1/recommendations/${encodeURIComponent(sessionId)}`,
    {
      method: "GET",
    }
  );
  return data;
}

/** GET /api/v1/rm/clients */
export async function getRMClientList(params: {
  search?: string;
  archetype?: string;
  drift_only?: boolean;
  limit?: number;
  offset?: number;
} = {}): Promise<RMClientsListResponse> {
  const query = new URLSearchParams();
  if (params.search) query.append("search", params.search);
  if (params.archetype) query.append("archetype", params.archetype);
  if (params.drift_only) query.append("drift_only", "true");
  if (params.limit) query.append("limit", params.limit.toString());
  if (params.offset) query.append("offset", params.offset.toString());

  const queryString = query.toString() ? `?${query.toString()}` : "";
  const { data } = await apiClient<RMClientsListResponse>(`/api/v1/rm/clients${queryString}`, {
    method: "GET",
  });
  return data;
}

/** GET /api/v1/rm/client/{user_id}/brief */
export async function getRMClientBrief(userId: string): Promise<RMBriefPack> {
  const { data } = await apiClient<RMBriefPack>(
    `/api/v1/rm/client/${encodeURIComponent(userId)}/brief`,
    {
      method: "GET",
    }
  );
  return data;
}

/** GET /api/v1/health */
export async function getSystemHealth(): Promise<SystemHealthResponse> {
  const { data } = await apiClient<SystemHealthResponse>("/api/v1/health", {
    method: "GET",
  });
  return data;
}
