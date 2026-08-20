"""Conversational AI Financial Coach Schemas."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ChatMessage(BaseModel):
    model_config = ConfigDict(frozen=True)
    role: str = Field(..., description="'user' | 'assistant' | 'system'")
    content: str = Field(..., description="Message text content")


class CoachChatRequest(BaseModel):
    model_config = ConfigDict(frozen=True)
    session_id: str = Field(..., description="Assessment session ID for context anchoring")
    message: str = Field(
        ..., min_length=1, max_length=1000, description="User's question or message"
    )
    conversation_history: list[ChatMessage] = Field(
        default_factory=list, description="Optional prior conversation turns"
    )


class CoachStreamChunk(BaseModel):
    model_config = ConfigDict(frozen=True)
    event: str = Field(..., description="start | token | suggestion | done | error")
    data: dict[str, Any] = Field(default_factory=dict)
