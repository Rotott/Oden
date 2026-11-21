from dataclasses import dataclass, field

from src.journal.domain.contribution import Contribution
from src.journal.domain.recording import Recording
from src.journal.domain.transcription import Transcription


@dataclass
class VoiceContribution(Contribution):
    """Represents a voice contribution to a journal entry."""

    recording: Recording = field(kw_only=True)
    transcription: Transcription | None = None
