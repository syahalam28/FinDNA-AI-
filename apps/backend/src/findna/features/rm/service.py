"""
Relationship Manager (RM) Service Layer.
"""

import time

from findna.features.agents.base import LLMClient
from findna.features.rm.logic import (
    compute_psychometric_drift,
    generate_compliance_notes_str,
    generate_psychological_framing_advice,
    generate_talking_points,
)
from findna.features.rm.storage import RMStorage
from findna.platform.exceptions import NotFoundException
from findna.platform.logging import get_logger
from findna.schemas.base import ArchetypeEnum
from findna.schemas.rm import RMBriefPack, RMClientsListResponse

logger = get_logger(__name__)


class RMService:
    """Service providing Relationship Manager dashboard capabilities, client rosters, and AI Brief Packs."""

    def __init__(self, storage: RMStorage, llm_client: LLMClient) -> None:
        self.storage = storage
        self.llm_client = llm_client

    async def list_clients(
        self,
        search: str | None = None,
        archetype: ArchetypeEnum | None = None,
        drift_only: bool = False,
        limit: int = 50,
        offset: int = 0,
    ) -> RMClientsListResponse:
        """Lists assigned RM clients with search, filtering, and pagination."""
        start_time = time.perf_counter()
        logger.info(
            f"Listing RM clients (search={search}, archetype={archetype}, offset={offset}, limit={limit})",
            extra={"operation": "rm_list_clients_start"},
        )

        clients, total_count = await self.storage.list_clients(
            search=search,
            archetype=archetype,
            drift_only=drift_only,
            limit=limit,
            offset=offset,
        )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Retrieved {len(clients)} RM clients (total={total_count})",
            extra={
                "operation": "rm_list_clients_complete",
                "duration_ms": duration_ms,
                "total_count": total_count,
            },
        )

        return RMClientsListResponse(
            total=total_count,
            limit=limit,
            offset=offset,
            clients=clients,
        )

    async def get_client_brief_pack(self, user_id: str) -> RMBriefPack:
        """Generates a comprehensive 1-page RM Brief Pack for high-impact client meetings."""
        start_time = time.perf_counter()
        logger.info(
            f"Generating RM Brief Pack for client {user_id}",
            extra={"operation": "rm_brief_pack_start", "user_id": user_id},
        )

        (
            user_dict,
            current_dna,
            recommendations,
            prev_dna,
        ) = await self.storage.get_client_brief_data(user_id)
        if not user_dict or not current_dna:
            raise NotFoundException(
                resource="Client",
                identifier=user_id,
            )

        # 1. Pure logic derivations
        talking_points = generate_talking_points(current_dna)
        framing_advice = generate_psychological_framing_advice(current_dna)
        drift_summary = compute_psychometric_drift(current_dna, prev_dna)
        compliance_notes = generate_compliance_notes_str(current_dna)

        # 2. Executive summary generation via LLM
        summary_prompt = (
            f"Generate concise 2-sentence executive summary for RM meeting.\n"
            f"Client: {user_dict.get('full_name')} ({current_dna.archetype.value})\n"
            f"Risk Tier: {current_dna.suitability_risk_tier.value}\n"
            f"Radar: Risk={current_dna.radar_scores.risk_appetite}, Loss={current_dna.radar_scores.loss_aversion}\n"
            f"Top product: {recommendations[0].product_name if recommendations else 'None'}"
        )
        ai_exec_summary = await self.llm_client.generate(summary_prompt)

        brief_pack = RMBriefPack(
            user_id=user_id,
            user_name=user_dict.get("full_name", "Valued Client"),
            session_id=current_dna.session_id,
            archetype=current_dna.archetype,
            radar_scores=current_dna.radar_scores,
            executive_summary=ai_exec_summary,
            recommended_talking_points=talking_points,
            psychological_framing_advice=framing_advice,
            recommended_cimb_bundle=recommendations,
            compliance_suitability_notes=compliance_notes,
            psychometric_drift=drift_summary,
        )

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"Generated RM Brief Pack for client {user_id}",
            extra={
                "operation": "rm_brief_pack_complete",
                "user_id": user_id,
                "duration_ms": duration_ms,
            },
        )
        return brief_pack
