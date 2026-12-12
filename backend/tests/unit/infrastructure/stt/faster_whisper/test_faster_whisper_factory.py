from types import SimpleNamespace
from unittest.mock import MagicMock

from src.infrastructure.stt.faster_whisper import (
    faster_whisper_factory as factory_module,
)
from src.infrastructure.stt.faster_whisper.faster_whisper_adapter import (
    FasterWhisperAdapter,
)
from src.journal.application.models.stt_input import STTInput
from src.journal.application.ports.stt_provider import STTProvider
from src.journal.domain.recording import AudioFormat

# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Faster Whisper model initialization
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_create_faster_whisper_adapter_initializes_model(
    monkeypatch,
    faster_whisper_config,
):
    model = MagicMock()
    whisper_model_constructor = MagicMock(return_value=model)

    monkeypatch.setattr(
        factory_module,
        "WhisperModel",
        whisper_model_constructor,
    )

    factory_module.create_faster_whisper_adapter(faster_whisper_config)

    whisper_model_constructor.assert_called_once_with(
        model_size_or_path="KBLab/kb-whisper-small",
        device="cpu",
        compute_type="int8",
        cpu_threads=4,
        revision="test-revision",
    )


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Faster Whisper adapter creation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_create_faster_whisper_adapter_returns_adapter(
    monkeypatch,
    faster_whisper_config,
):
    model = MagicMock()
    model.transcribe.return_value = (
        iter([]),
        SimpleNamespace(language="sv"),
    )

    monkeypatch.setattr(
        factory_module,
        "WhisperModel",
        MagicMock(return_value=model),
    )

    adapter = factory_module.create_faster_whisper_adapter(faster_whisper_config)

    assert isinstance(adapter, STTProvider)
    assert isinstance(adapter, FasterWhisperAdapter)

    # Verify that the returned adapter uses the constructed model.
    stt_input = STTInput(
        audio_data=b"fLaC" + b"\x00" * 20,
        audio_format=AudioFormat.FLAC,
    )

    result = adapter.transcribe(stt_input)

    model.transcribe.assert_called_once()

    assert result.text == ""
    assert result.model_id == faster_whisper_config.model_id
    assert result.model_version == faster_whisper_config.revision
