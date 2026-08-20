/**
 * Financial DNA Psychometric Scores and Assessment Result Models.
 */
import { ArchetypeEnum, CognitiveBiasEnum, RiskLevelEnum } from "./base";

export interface PsychometricScores {
  risk_appetite: number;
  loss_aversion: number;
  time_horizon: number;
  emotional_resilience: number;
  financial_discipline: number;
  market_confidence: number;
  cognitive_biases: (CognitiveBiasEnum | string)[];
}

export interface FinancialDNAResult {
  session_id: string;
  user_id: string;
  archetype: ArchetypeEnum | string;
  archetype_tagline: string;
  archetype_badge_url?: string | null;
  radar_scores: PsychometricScores;
  dna_summary: string;
  key_strengths: string[];
  potential_blindspots: string[];
  suitability_risk_tier: RiskLevelEnum | string;
  confidence_score?: number;
  created_at: string;
}
