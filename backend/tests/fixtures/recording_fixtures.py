from datetime import UTC, datetime

import pytest

from src.journal.domain.recording import AudioFormat, Recording


@pytest.fixture
def recording() -> Recording:
    """A standard ~2min audio recording."""
    return Recording(
        duration_seconds=120.5,
        sample_rate=44100,
        channel_count=1,
        audio_format=AudioFormat.WAV,
    )


@pytest.fixture
def short_recording() -> Recording:
    """A short 5sek audio recording."""
    return Recording(duration_seconds=5.0, sample_rate=22050, channel_count=1, audio_format=AudioFormat.MP3)


@pytest.fixture
def recording_with_created_at() -> Recording:
    return Recording(
        duration_seconds=60,
        sample_rate=16000,
        channel_count=1,
        created_at=datetime(2026, 12, 5, 14, 30, tzinfo=UTC),
        audio_format=AudioFormat.FLAC,
    )
