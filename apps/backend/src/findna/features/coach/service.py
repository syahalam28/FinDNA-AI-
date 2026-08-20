"""
Conversational AI Coach Service Layer.
"""

import time
from collections.abc import AsyncIterator

from findna.features.agents.coach_agent import CoachAgent
from findna.features.coach.storage import CoachStorage
from findna.platform.logging import get_logger
from findna.schemas.coach import CoachChatRequest

logger = get_logger(__name__)


class CoachService:
    """Service handling real-time interactive AI coaching."""

    def __init__(self, storage: CoachStorage, coach_agent: CoachAgent) -> None:
        self.storage = storage
        self.coach_agent = coach_agent

    async def stream_chat(self, request: CoachChatRequest) -> AsyncIterator[str]:
        """Streams SSE tokens conditioned on user DNA and session history."""
        start_time = time.perf_counter()
        session_id = request.session_id
        logger.info(
            f"Starting AI Coach stream for session {session_id}",
            extra={"operation": "coach_stream_request", "session_id": session_id},
        )

        # 1. Fetch user DNA and recommended products context
        dna, recommendations = await self.storage.get_session_context(session_id)

        # 2. Persist incoming user message
        await self.storage.save_chat_message(
            session_id=session_id,
            sender="user",
            content=request.message,
        )

        # 3. Stream SSE response chunks from Coach Agent
        history_dicts = [
            {
                "role": m.role.value if hasattr(m.role, "value") else str(m.role),
                "content": m.content,
            }
            for m in request.conversation_history
        ]

        async for chunk in self.coach_agent.stream_coach_chat(
            session_id=session_id,
            user_message=request.message,
            dna=dna,
            recommendations=recommendations,
            history=history_dicts,
        ):
            yield chunk

        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            f"AI Coach stream completed for session {session_id}",
            extra={
                "operation": "coach_stream_success",
                "session_id": session_id,
                "duration_ms": duration_ms,
            },
        )
