from dataclasses import dataclass

from src.journal.domain.language import SupportedSTTLanguage as Language
from src.journal.domain.recording import AudioFormat


@dataclass(frozen=True)
class STTInput:
    """Defines the audio supplied to an STT provider."""

    audio_data: bytes
    audio_format: AudioFormat  # TODO check the overlapp, is this the right datatype or
    # should a new type for stt input be created -->
    #  can the assigned recrod audio format be reused here?
    sample_rate: int | None = None
    language: Language | None = None
