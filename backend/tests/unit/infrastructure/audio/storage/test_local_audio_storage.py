from datetime import datetime

import pytest

from src.infrastructure.audio.storage.local_audio_storage import LocalAudioStorage
from src.journal.domain.recording import AudioFormat, Recording


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Initialization and default values
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_local_audio_storage_uses_provided_root_directory(tmp_path):
    storage = LocalAudioStorage(root_dir=tmp_path)
    assert storage._root_dir == tmp_path


def test_local_audio_storage_uses_default_root_directory():
    storage = LocalAudioStorage()
    assert storage._root_dir == LocalAudioStorage.DEFAULT_AUDIO_STORAGE_PATH


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Saving recordings
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_save_creates_recording_file(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    path = local_audio_storage._get_path(recording_with_created_at)
    assert path.is_file()


def test_save_stores_audio_data(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    path = local_audio_storage._get_path(recording_with_created_at)
    assert path.read_bytes() == audio_data


def test_save_creates_nested_directories(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    path = local_audio_storage._get_path(recording_with_created_at)
    assert path.parent.is_dir()


def test_save_uses_expected_directory_structure(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    path = local_audio_storage._get_path(recording_with_created_at)
    assert path.parent == (local_audio_storage._root_dir / "2026" / "12" / "05")
    assert path.name == f"{recording_with_created_at.id}.flac"


def test_save_rejects_non_flac_recording(local_audio_storage, recording_with_created_at, audio_data):
    recording_with_created_at.audio_format = AudioFormat.WAV
    with pytest.raises(
        ValueError,
        match="Wrong format, only FLAC recordings are supported.",
    ):
        local_audio_storage.save(recording_with_created_at, audio_data)


def test_save_rejects_empty_audio_data(local_audio_storage, recording_with_created_at):
    with pytest.raises(ValueError, match="Audio data cannot be empty."):
        local_audio_storage.save(recording_with_created_at, b"")


def test_save_does_not_overwrite_existing_recording(
    local_audio_storage,
    recording_with_created_at,
    audio_data,
):
    local_audio_storage.save(recording_with_created_at, audio_data)

    with pytest.raises(FileExistsError):
        local_audio_storage.save(recording_with_created_at, b"different-audio-data")

    assert local_audio_storage.load(recording_with_created_at) == audio_data


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Loading recordings
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_load_returns_stored_audio_data(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    result = local_audio_storage.load(recording_with_created_at)
    assert result == audio_data


def test_load_returns_bytes(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    result = local_audio_storage.load(recording_with_created_at)
    assert isinstance(result, bytes)


def test_load_raises_error_when_recording_does_not_exist(
    local_audio_storage,
    recording_with_created_at,
):
    with pytest.raises(FileNotFoundError):
        local_audio_storage.load(recording_with_created_at)


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Deleting recordings
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_delete_removes_recording_file(local_audio_storage, recording_with_created_at, audio_data):
    local_audio_storage.save(recording_with_created_at, audio_data)
    path = local_audio_storage._get_path(recording_with_created_at)
    local_audio_storage.delete(recording_with_created_at)
    assert not path.exists()


def test_delete_does_not_affect_other_recordings(
    local_audio_storage,
    recording_with_created_at,
    audio_data,
):
    other_recording = Recording(
        duration_seconds=30,
        sample_rate=16000,
        channel_count=1,
        created_at=recording_with_created_at.created_at,
        audio_format=AudioFormat.FLAC,
    )

    local_audio_storage.save(recording_with_created_at, audio_data)
    local_audio_storage.save(other_recording, b"other-audio-data")

    local_audio_storage.delete(recording_with_created_at)

    assert not local_audio_storage._get_path(recording_with_created_at).exists()
    assert local_audio_storage.load(other_recording) == b"other-audio-data"


def test_delete_raises_error_when_recording_does_not_exist(
    local_audio_storage,
    recording_with_created_at,
):
    with pytest.raises(FileNotFoundError):
        local_audio_storage.delete(recording_with_created_at)


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Path generation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_get_path_uses_recording_timestamp(local_audio_storage, recording_with_created_at):
    path = local_audio_storage._get_path(recording_with_created_at)

    assert path == (local_audio_storage._root_dir / "2026" / "12" / "05" / f"{recording_with_created_at.id}.flac")


def test_get_path_converts_timestamp_to_utc(local_audio_storage):
    recording_with_created_at = Recording(
        duration_seconds=10,
        sample_rate=16000,
        channel_count=1,
        created_at=datetime.fromisoformat("2026-12-05T16:30:00+02:00"),
        audio_format=AudioFormat.FLAC,
    )

    path = local_audio_storage._get_path(recording_with_created_at)

    # Note: 16:30 at UTC+02:00 corresponds to 14:30 UTC.
    assert path == (local_audio_storage._root_dir / "2026" / "12" / "05" / f"{recording_with_created_at.id}.flac")


@pytest.mark.parametrize(
    "timestamp",
    [
        datetime(2026, 12, 5, 14, 30),
        datetime(2026, 12, 5, 14, 30, tzinfo=None),
    ],
)
def test_get_path_rejects_naive_timestamp(local_audio_storage, timestamp):
    recording = Recording(
        duration_seconds=10,
        sample_rate=16000,
        channel_count=1,
        created_at=timestamp,
        audio_format=AudioFormat.FLAC,
    )

    with pytest.raises(
        ValueError,
        match="Recording timestamp must be timezone-aware.",
    ):
        local_audio_storage._get_path(recording)
