"""
Conversational AI Coach API Router.
"""

from fastapi import APIRouter, status
from fastapi.responses import StreamingResponse

from findna.features.coach.service import CoachService
from findna.schemas.coach import CoachChatRequest


def create_coach_router(coach_service: CoachService) -> APIRouter:
    """Factory function creating APIRouter for AI Coach with SSE streaming."""
    router = APIRouter(prefix="/api/v1/coach", tags=["AI Coach & Behavioral Nudges"])

    @router.post(
        "/chat",
        status_code=status.HTTP_200_OK,
        summary="Stream AI Coach Chat (SSE)",
        description="Initiates Server-Sent Events (SSE) stream for interactive conversational coaching conditioned on user Financial DNA.",
    )
    async def chat_with_coach(request: CoachChatRequest) -> StreamingResponse:
        return StreamingResponse(
            coach_service.stream_chat(request),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
            },
        )

    return router
