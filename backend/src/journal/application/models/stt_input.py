from dataclasses import dataclass

from src.journal.domain.language import SupportedSTTLanguage as Language
from src.journal.domain.recording import AudioFormat


@dataclass(frozen=True)
class STTInput:
    """Defines the audio supplied to an STT provider."""

    audio_data: bytes
    audio_format: AudioFormat
    sample_rate: int | None = None
    language: Language | None = None
