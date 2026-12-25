"""Recall.ai adapter skeleton implementing MeetingProvider (Phase 4 target).

Live API calls and audio streaming will be implemented and validated against a
real Google Meet session in Phase 4 once RECALL_API_KEY is configured.
"""

from collections.abc import AsyncIterator

from app.core.config import get_settings
from app.modules.meetings.providers.base import (
    AudioFrameEvent,
    MeetingBotConfig,
    MeetingBotSession,
    MeetingProvider,
)


class RecallAIMeetingProvider(MeetingProvider):
    """Initial candidate Google Meet media provider via Recall.ai."""

    def __init__(self) -> None:
        settings = get_settings()
        self._api_key = settings.RECALL_API_KEY
        self._region = settings.RECALL_REGION

    def _ensure_configured(self) -> None:
        if not self._api_key:
            raise RuntimeError(
                "RECALL_API_KEY is not configured. Set it in .env before using Recall.ai."
            )

    async def create_and_join_bot(self, config: MeetingBotConfig) -> MeetingBotSession:
        self._ensure_configured()
        raise NotImplementedError("Recall.ai bot creation is scheduled for Phase 4.")

    async def get_bot_status(self, provider_bot_id: str) -> MeetingBotSession:
        self._ensure_configured()
        raise NotImplementedError("Recall.ai status polling is scheduled for Phase 4.")

    async def stream_audio_in(self, provider_bot_id: str) -> AsyncIterator[AudioFrameEvent]:
        self._ensure_configured()
        raise NotImplementedError("Recall.ai live audio streaming is scheduled for Phase 4.")
        yield  # pragma: no cover

    async def send_audio_out(
        self, provider_bot_id: str, pcm_bytes: bytes, sample_rate_hz: int = 16000
    ) -> None:
        self._ensure_configured()
        raise NotImplementedError("Recall.ai audio output is scheduled for Phase 4.")

    async def leave_meeting(self, provider_bot_id: str) -> None:
        self._ensure_configured()
        raise NotImplementedError("Recall.ai leave meeting is scheduled for Phase 4.")
