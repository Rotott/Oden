from datetime import UTC
from pathlib import Path
from typing import Final

from src.journal.application.ports.recording_storage import RecordingStorage
from src.journal.domain.recording import AudioFormat, Recording


class LocalAudioStorage(RecordingStorage):
    """Local filesystem implementation of the RecordingStorage protocol."""

    DEFAULT_AUDIO_STORAGE_PATH: Final[Path] = Path(
        "data/private/audio/recordings"
    )  # TODO Refactor to use config instead

    def __init__(self, root_dir: Path = DEFAULT_AUDIO_STORAGE_PATH) -> None:
        self._root_dir = root_dir

    def save(self, recording: Recording, audio_data: bytes) -> None:
        """Persist an encoded audio recording."""

        is_wrong_audio_format: bool = recording.audio_format is not AudioFormat.FLAC

        if is_wrong_audio_format:
            raise ValueError("Wrong format, only FLAC recordings are supported.")

        if not audio_data:
            raise ValueError("Audio data cannot be empty.")

        path: Path = self._get_path(recording)
        path.parent.mkdir(parents=True, exist_ok=True)

        # Exclusive creation prevents accidental overwrites.
        with path.open("xb") as file:
            file.write(audio_data)

    def load(self, recording: Recording) -> bytes:
        """Retrieve an audio recording."""

        path: Path = self._get_path(recording)
        return path.read_bytes()

    def delete(self, recording: Recording) -> None:
        """Delete an audio recording."""

        path: Path = self._get_path(recording)
        path.unlink()

    def _get_path(self, recording: Recording) -> Path:
        """Derive the storage path from recording metadata."""

        recording_timestamp = recording.created_at

        if recording_timestamp.tzinfo is None or recording_timestamp.utcoffset() is None:
            raise ValueError("Recording timestamp must be timezone-aware.")

        recording_timestamp = recording_timestamp.astimezone(UTC)

        return (
            self._root_dir
            / recording_timestamp.strftime("%Y")
            / recording_timestamp.strftime("%m")
            / recording_timestamp.strftime("%d")
            / f"{recording.id}.flac"
        )
