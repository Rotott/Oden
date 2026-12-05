from pathlib import Path

import pytest

from src.infrastructure.audio.storage.local_audio_storage import LocalAudioStorage


@pytest.fixture
def local_audio_storage(tmp_path: Path) -> LocalAudioStorage:
    return LocalAudioStorage(root_dir=tmp_path)


@pytest.fixture
def audio_data() -> bytes:
    return b"fake-flac-audio-data"
