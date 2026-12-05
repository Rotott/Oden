from typing import Protocol

from src.journal.domain.recording import Recording


class RecordingStorage(Protocol):
    """Defines persistence operations for audio recordings."""

    def save(self, recording: Recording, audio_data: bytes) -> None: ...

    def load(self, recording: Recording) -> bytes: ...

    def delete(self, recording: Recording) -> None: ...
