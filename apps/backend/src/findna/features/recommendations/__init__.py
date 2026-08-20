"""Recommendations Feature Module."""

from findna.features.recommendations.catalog import CIMB_PRODUCT_CATALOG, CIMBProductDef
from findna.features.recommendations.router import create_recommendations_router
from findna.features.recommendations.service import RecommendationsService
from findna.features.recommendations.storage import RecommendationsStorage
from findna.features.recommendations.storage_db import SqlRecommendationsStorage
from findna.features.recommendations.storage_mock import InMemoryRecommendationsStorage

__all__ = [
    "CIMB_PRODUCT_CATALOG",
    "CIMBProductDef",
    "InMemoryRecommendationsStorage",
    "RecommendationsService",
    "RecommendationsStorage",
    "SqlRecommendationsStorage",
    "create_recommendations_router",
]
