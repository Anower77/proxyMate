"""Provider-independent MeetingProvider interface.

All domain logic must depend only on this interface, never on vendor SDKs.
Note: Google Meet Developer Preview Media API is scheduled for discontinuation
on January 15, 2027 and must NOT be used as the core integration.
"""

from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class MeetingBotConfig(BaseModel):
    """Parameters required to dispatch an identified ProxyMate bot into a meeting."""

    meeting_url: str
    bot_name: str = "ProxyMate (AI Representative for Anower Hossain)"
    disclosure_message: str
    realtime_audio_ws_url: str | None = None


class MeetingBotSession(BaseModel):
    """Provider-agnostic handle for an active or joining meeting bot."""

    provider_name: str
    provider_bot_id: str
    status: Literal[
        "created",
        "joining",
        "waiting_room",
        "in_call",
        "leaving",
        "completed",
        "failed",
    ]
    joined_at: datetime | None = None


class AudioFrameEvent(BaseModel):
    """Normalized live audio frame with speaker attribution."""

    speaker_id: str | None = None
    speaker_name: str | None = None
    pcm_bytes: bytes
    sample_rate_hz: int = 16000
    timestamp_ms: int


class MeetingProvider(ABC):
    """Abstract contract for real-time meeting media providers."""

    @abstractmethod
    async def create_and_join_bot(self, config: MeetingBotConfig) -> MeetingBotSession:
        """Create a meeting bot and initiate joining the meeting URL."""

    @abstractmethod
    async def get_bot_status(self, provider_bot_id: str) -> MeetingBotSession:
        """Query current bot lifecycle state."""

    @abstractmethod
    async def stream_audio_in(self, provider_bot_id: str) -> AsyncIterator[AudioFrameEvent]:
        """Stream live participant audio events from the meeting."""

    @abstractmethod
    async def send_audio_out(
        self, provider_bot_id: str, pcm_bytes: bytes, sample_rate_hz: int = 16000
    ) -> None:
        """Inject synthesized speech audio into the meeting."""

    @abstractmethod
    async def leave_meeting(self, provider_bot_id: str) -> None:
        """Gracefully disconnect the bot from the meeting."""
