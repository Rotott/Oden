from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from src.journal.domain.utils import utc_now


class AudioFormat(Enum):
    """Supported audio encoding formats."""

    FLAC = "flac"  # TODO [Add] test
    WAV = "wav"  # TODO [Add] test
    MP3 = "mp3"  # TODO [Add] test


@dataclass
class Recording:
    """Represents an original audio recording."""

    duration_seconds: float
    sample_rate: int
    channel_count: int
    audio_format: AudioFormat

    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=utc_now)
