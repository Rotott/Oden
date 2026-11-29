from dataclasses import dataclass

from stt_utils import SupportedSTTLanguage as Language


@dataclass(frozen=True)
class STTResult:
    """Defines the standardized output returned by an STT provider."""

    text: str
    model_id: str
    model_version: str
    language: Language | None = None
