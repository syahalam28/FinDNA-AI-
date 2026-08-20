"""Unit tests for Product Recommendations service and router."""

import pytest
from httpx import ASGITransport, AsyncClient

from findna.features.recommendations.router import create_recommendations_router
from findna.features.recommendations.service import RecommendationsService
from findna.features.recommendations.storage_mock import InMemoryRecommendationsStorage
from findna.platform.exceptions import NotFoundException
from findna.platform.server import create_app
from findna.schemas.base import ArchetypeEnum, ProductCategoryEnum, RiskLevelEnum
from findna.schemas.recommendations import ProductRecommendation, RecommendationsResponse


@pytest.fixture
def sample_recs_response() -> RecommendationsResponse:
    return RecommendationsResponse(
        session_id="ses_rec_test",
        user_id="usr_rec_test",
        archetype=ArchetypeEnum.CALCULATED_STRATEGIST,
        recommendations=[
            ProductRecommendation(
                product_id="prod_principal_asia_growth",
                product_name="Principal Asia Pacific Dynamic Growth Fund",
                category=ProductCategoryEnum.UNIT_TRUST,
                match_score=94.5,
                risk_level=RiskLevelEnum.GROWTH,
                expected_return_pct=9.5,
                min_investment_myr=500.0,
                recommendation_reason="Strong match for high time horizon and growth appetite.",
                cimb_product_url="https://cimb.com/fund",
                regulatory_suitability_passed=True,
            )
        ],
    )


@pytest.mark.asyncio
async def test_recommendations_service(sample_recs_response: RecommendationsResponse) -> None:
    storage = InMemoryRecommendationsStorage(data={"ses_rec_test": sample_recs_response})
    service = RecommendationsService(storage=storage)

    resp = await service.get_recommendations("ses_rec_test")
    assert resp.session_id == "ses_rec_test"
    assert len(resp.recommendations) == 1
    assert resp.recommendations[0].match_score == 94.5


@pytest.mark.asyncio
async def test_recommendations_not_found() -> None:
    storage = InMemoryRecommendationsStorage()
    service = RecommendationsService(storage=storage)
    with pytest.raises(NotFoundException):
        await service.get_recommendations("ses_unknown")


@pytest.mark.asyncio
async def test_recommendations_http_endpoint(sample_recs_response: RecommendationsResponse) -> None:
    storage = InMemoryRecommendationsStorage(data={"ses_rec_test": sample_recs_response})
    service = RecommendationsService(storage=storage)
    app = create_app()
    app.include_router(create_recommendations_router(service))

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        res = await client.get("/api/v1/recommendations/ses_rec_test")
        assert res.status_code == 200
        assert res.json()["recommendations"][0]["product_id"] == "prod_principal_asia_growth"
