/**
 * CIMB Product Recommendations Schemas.
 */
import { ArchetypeEnum, ProductCategoryEnum, RiskLevelEnum } from "./base";

export interface ProductRecommendation {
  product_id: string;
  product_name: string;
  category: ProductCategoryEnum | string;
  match_score?: number;
  suitability_match_pct?: number;
  risk_level: RiskLevelEnum | string;
  expected_return_pct?: number | null;
  target_return_pct?: number | null;
  min_investment_myr: number;
  recommendation_reason?: string;
  suitability_reason?: string;
  description?: string;
  cimb_product_url?: string | null;
  regulatory_suitability_passed?: boolean;
}

export interface RecommendationsResponse {
  session_id: string;
  user_id?: string;
  archetype: ArchetypeEnum | string;
  recommendations?: ProductRecommendation[];
  products?: ProductRecommendation[];
  generated_at?: string;
}
