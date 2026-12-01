from typing import Protocol

from src.journal.application.models.stt_input import STTInput
from src.journal.application.models.stt_result import STTResult


class STTError(Exception):
    """Base exception for speech-to-text processing failures."""


class STTProvider(Protocol):
    """Port defining the application-facing STT interface."""

    def transcribe(self, audio: STTInput) -> STTResult:
        """Transcribe audio and return a standardized result.

        Raises:
            STTError: If transcription fails or cannot be completed.
        """
        ...


# TODO: Add tests for this port
