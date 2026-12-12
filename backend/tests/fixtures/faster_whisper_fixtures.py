from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from src.infrastructure.stt.faster_whisper.faster_whisper_adapter import (
    FasterWhisperAdapter,
)
from src.infrastructure.stt.faster_whisper.faster_whisper_config import (
    FasterWhisperConfig,
)
from src.journal.application.models.stt_input import STTInput
from src.journal.domain.recording import AudioFormat


@pytest.fixture
def faster_whisper_model():
    return MagicMock()


@pytest.fixture
def faster_whisper_adapter(faster_whisper_model):
    return FasterWhisperAdapter(
        model=faster_whisper_model,
        model_id="KBLab/kb-whisper-small",
        model_version="test-revision",
    )


@pytest.fixture
def faster_whisper_config():
    return FasterWhisperConfig(
        model_id="KBLab/kb-whisper-small",
        revision="test-revision",
        device="cpu",
        compute_type="int8",
        cpu_threads=4,
    )


@pytest.fixture
def flac_audio_data():
    # Sufficient for testing the adapter's header validation.
    # *NOTE* This is *NOT* a complete, decodable FLAC file.
    return b"fLaC" + b"\x00" * 20


@pytest.fixture
def wav_audio_data():
    # Sufficient for testing the adapter's RIFF/WAVE header validation.
    # *NOTE* This is *NOT* a complete, decodable WAV file.
    return b"RIFF" + b"\x00" * 4 + b"WAVE" + b"\x00" * 20


@pytest.fixture
def flac_stt_input(flac_audio_data):
    return STTInput(
        audio_data=flac_audio_data,
        audio_format=AudioFormat.FLAC,
    )


@pytest.fixture
def wav_stt_input(wav_audio_data):
    return STTInput(
        audio_data=wav_audio_data,
        audio_format=AudioFormat.WAV,
    )


@pytest.fixture
def faster_whisper_result():
    return (
        iter(
            [
                SimpleNamespace(text=" Hello"),
                SimpleNamespace(text=" world."),
            ]
        ),
        SimpleNamespace(language="sv"),
    )
