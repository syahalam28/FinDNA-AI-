from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncEngine

from findna.features.agents.base import get_llm_client
from findna.features.agents.coach_agent import CoachAgent
from findna.features.agents.pipeline import FinancialDNAPipeline
from findna.features.assessment.router import create_assessment_router
from findna.features.assessment.service import AssessmentService
from findna.features.assessment.storage_db import SqlAssessmentStorage
from findna.features.coach.router import create_coach_router
from findna.features.coach.service import CoachService
from findna.features.coach.storage_db import SqlCoachStorage
from findna.features.dna.router import create_dna_router
from findna.features.dna.service import DNAService
from findna.features.dna.storage_db import SqlDNAStorage
from findna.features.health.router import create_health_router
from findna.features.health.service import HealthService
from findna.features.health.storage_db import SqlHealthStorage
from findna.features.recommendations.router import create_recommendations_router
from findna.features.recommendations.service import RecommendationsService
from findna.features.recommendations.storage_db import SqlRecommendationsStorage
from findna.features.rm.router import create_rm_router
from findna.features.rm.service import RMService
from findna.features.rm.storage_db import SqlRMStorage
from findna.platform.config import Settings, get_settings
from findna.platform.database import get_engine, get_session_factory
from findna.platform.server import create_app


def build_application(
    settings: Settings | None = None,
    engine: AsyncEngine | None = None,
) -> FastAPI:
    """Builds and wires the FastAPI application with its platform and feature dependencies."""
    if settings is None:
        settings = get_settings()

    # 1. Platform Infrastructure
    if engine is None:
        engine = get_engine(database_url=settings.database_url, echo=settings.db_echo)
    session_factory = get_session_factory(engine)
    llm_client = get_llm_client(settings=settings)

    # 2. App Shell & Middleware Factory
    app = create_app(settings=settings, engine=engine)

    # Store references on state for dependency extraction if needed
    app.state.settings = settings
    app.state.engine = engine
    app.state.session_factory = session_factory
    app.state.llm_client = llm_client

    # 3. AI Pipeline Core
    pipeline = FinancialDNAPipeline(llm_client=llm_client, settings=settings)
    coach_agent = CoachAgent(llm_client=llm_client)

    # 4. Feature Slices Wiring

    # Feature: Health & Readiness
    health_storage = SqlHealthStorage(engine=engine)
    health_service = HealthService(
        storage=health_storage,
        version=settings.app_version,
        environment=settings.environment,
    )
    health_router = create_health_router(health_service=health_service)
    app.include_router(health_router)

    # Feature: Assessment & Telemetry
    assessment_storage = SqlAssessmentStorage(engine=engine)
    assessment_service = AssessmentService(
        storage=assessment_storage,
        pipeline=pipeline,
    )
    assessment_router = create_assessment_router(assessment_service=assessment_service)
    app.include_router(assessment_router)

    # Feature: Financial DNA Profiles
    dna_storage = SqlDNAStorage(engine=engine)
    dna_service = DNAService(storage=dna_storage)
    dna_router = create_dna_router(dna_service=dna_service)
    app.include_router(dna_router)

    # Feature: Product Matchmaking & Recommendations
    recommendations_storage = SqlRecommendationsStorage(engine=engine)
    recommendations_service = RecommendationsService(storage=recommendations_storage)
    recommendations_router = create_recommendations_router(
        recommendations_service=recommendations_service
    )
    app.include_router(recommendations_router)

    # Feature: AI Coach & Behavioral Nudges
    coach_storage = SqlCoachStorage(engine=engine)
    coach_service = CoachService(storage=coach_storage, coach_agent=coach_agent)
    coach_router = create_coach_router(coach_service=coach_service)
    app.include_router(coach_router)

    # Feature: Relationship Manager (RM) Portal
    rm_storage = SqlRMStorage(engine=engine)
    rm_service = RMService(storage=rm_storage, llm_client=llm_client)
    rm_router = create_rm_router(rm_service=rm_service)
    app.include_router(rm_router)

    return app


# Root ASGI application instance for uvicorn
app = build_application()


if __name__ == "__main__":
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "findna.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )
