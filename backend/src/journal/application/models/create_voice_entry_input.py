from dataclasses import dataclass
from uuid import UUID

from src.journal.domain.recording import AudioFormat


@dataclass(frozen=True)
class CreateVoiceEntryInput:
    """Input required to create a voice journal entry."""

    audio_data: bytes
    audio_format: AudioFormat  # TODO check the overlapp, is this the right datatype or should
    # a new type for stt input be created
    # --> can the assigned recrod audio format be reused here?
    sample_rate: int
    channel_count: int
    duration_seconds: float
    journal_id: UUID
    folder_id: UUID
    title: str | None = None
