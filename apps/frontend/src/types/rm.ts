/**
 * Relationship Manager (RM) Intelligence Schemas.
 */
import { ArchetypeEnum, RiskLevelEnum } from "./base";
import { PsychometricScores } from "./dna";
import { ProductRecommendation } from "./recommendations";

export interface PsychometricDriftSummary {
  drift_detected: boolean;
  drift_magnitude?: number;
  risk_appetite_delta?: number;
  loss_aversion_delta?: number;
  previous_archetype?: ArchetypeEnum | string | null;
  current_archetype?: ArchetypeEnum | string;
  drift_severity?: "NONE" | "LOW" | "MODERATE" | "HIGH" | string;
}

export interface ClientSummary {
  user_id: string;
  user_name: string;
  session_id?: string;
  latest_session_id?: string;
  archetype: ArchetypeEnum | string;
  suitability_risk_tier?: RiskLevelEnum | string;
  risk_tier?: RiskLevelEnum | string;
  risk_appetite?: number;
  emotional_resilience?: number;
  confidence_score?: number;
  behavioral_drift_flag?: boolean;
  drift_summary?: PsychometricDriftSummary;
  completed_at?: string;
  last_assessed?: string;
}

export interface RMClientsListResponse {
  total: number;
  limit?: number;
  offset?: number;
  clients: ClientSummary[];
}

export interface RMBriefPack {
  user_id: string;
  user_name: string;
  session_id?: string;
  archetype: ArchetypeEnum | string;
  risk_tier?: string;
  radar_scores?: PsychometricScores;
  executive_summary: string;
  recommended_talking_points?: string[];
  talking_points: string[];
  psychological_framing_advice: string;
  recommended_cimb_bundle?: ProductRecommendation[];
  recommended_products: ProductRecommendation[];
  compliance_suitability_notes?: string;
  bnm_compliance_notes?: string;
  psychometric_drift?: PsychometricDriftSummary | null;
  drift_summary?: PsychometricDriftSummary | null;
  generated_at?: string;
}
