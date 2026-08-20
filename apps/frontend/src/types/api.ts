/**
 * Common API Envelope and Error Types.
 */

export interface ErrorItem {
  field?: string;
  issue: string;
  message: string;
}

export interface ProblemDetails {
  type: string;
  title: string;
  status: number;
  detail: string;
  instance: string;
  code: string;
  correlation_id: string;
  timestamp: string;
  errors?: ErrorItem[];
}

export interface SystemHealthResponse {
  status: "healthy" | "degraded" | "unhealthy";
  version: string;
  timestamp: string;
  database: {
    status: "connected" | "disconnected" | "error";
    latency_ms: number;
  };
  environment: string;
}
