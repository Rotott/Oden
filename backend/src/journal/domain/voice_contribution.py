from dataclasses import dataclass, field

from backend.src.journal.domain.base_contribution import BaseContribution
from src.journal.domain.recording import Recording
from src.journal.domain.transcription import Transcription


@dataclass
class VoiceContribution(BaseContribution):
    """Represents a voice contribution to a journal entry."""

    recording: Recording = field(kw_only=True)
    transcription: Transcription | None = None
