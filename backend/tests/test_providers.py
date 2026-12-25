"""Tests for MeetingProvider interface boundaries and unconfigured adapter guardrails."""

import pytest

from app.modules.meetings.providers.base import MeetingBotConfig, MeetingProvider
from app.modules.meetings.providers.recall_ai import RecallAIMeetingProvider


def test_recall_provider_implements_abstract_interface() -> None:
    provider = RecallAIMeetingProvider()
    assert isinstance(provider, MeetingProvider)


@pytest.mark.asyncio
async def test_recall_provider_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from app.core.config import get_settings

    monkeypatch.setenv("RECALL_API_KEY", "")
    get_settings.cache_clear()
    provider = RecallAIMeetingProvider()

    with pytest.raises(RuntimeError, match="RECALL_API_KEY"):
        await provider.create_and_join_bot(
            MeetingBotConfig(
                meeting_url="https://meet.google.com/abc-defg-hij",
                disclosure_message="Hello, I am ProxyMate.",
            )
        )
    get_settings.cache_clear()
