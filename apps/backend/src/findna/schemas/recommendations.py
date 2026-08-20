"""Product Recommendations Schemas."""

from pydantic import BaseModel, ConfigDict, Field

from findna.schemas.base import ArchetypeEnum, ProductCategoryEnum, RiskLevelEnum


class ProductRecommendation(BaseModel):
    model_config = ConfigDict(frozen=True)
    product_id: str = Field(..., description="Unique product SKU")
    product_name: str = Field(..., description="CIMB product name")
    category: ProductCategoryEnum
    match_score: float = Field(
        ..., ge=0.0, le=100.0, description="Relevance fit percentage (0-100)"
    )
    risk_level: RiskLevelEnum
    expected_return_pct: float | None = Field(
        default=None, description="Indicative annualized return/dividend"
    )
    min_investment_myr: float = Field(..., ge=0.0, description="Minimum entry amount in MYR")
    recommendation_reason: str = Field(..., description="Why this matches the user's DNA profile")
    cimb_product_url: str | None = None
    regulatory_suitability_passed: bool = Field(default=True)


class RecommendationsResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str
    user_id: str
    archetype: ArchetypeEnum
    recommendations: list[ProductRecommendation]
