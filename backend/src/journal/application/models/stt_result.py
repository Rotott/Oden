from dataclasses import dataclass

from src.journal.domain.language import SupportedSTTLanguage as Language


@dataclass(frozen=True)
class STTResult:
    """Defines the standardized output returned by an STT provider."""

    text: str
    model_id: str  # TODO / TBD rename to, alt. rename to : modle_name ?
    model_version: str
    language: Language | None = None
