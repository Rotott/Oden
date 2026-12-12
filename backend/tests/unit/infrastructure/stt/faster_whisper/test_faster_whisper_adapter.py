from io import BytesIO

import pytest

from src.journal.application.models.stt_input import STTInput
from src.journal.application.ports.stt_provider import STTError
from src.journal.domain.language import SupportedSTTLanguage
from src.journal.domain.recording import AudioFormat

# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Successful transcription
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


@pytest.mark.parametrize(
    "stt_input_fixture",
    ["flac_stt_input", "wav_stt_input"],
)
def test_transcribe_accepts_supported_formats(
    request,
    faster_whisper_adapter,
    faster_whisper_model,
    faster_whisper_result,
    stt_input_fixture,
):
    stt_input = request.getfixturevalue(stt_input_fixture)
    faster_whisper_model.transcribe.return_value = faster_whisper_result

    result = faster_whisper_adapter.transcribe(stt_input)

    assert result.text == "Hello world."
    assert result.language == SupportedSTTLanguage.SWEDISH
    assert result.model_id == "KBLab/kb-whisper-small"
    assert result.model_version == "test-revision"


def test_transcribe_passes_audio_to_model(
    faster_whisper_adapter,
    faster_whisper_model,
    faster_whisper_result,
    flac_stt_input,
):
    faster_whisper_model.transcribe.return_value = faster_whisper_result

    faster_whisper_adapter.transcribe(flac_stt_input)

    faster_whisper_model.transcribe.assert_called_once()

    audio_stream = faster_whisper_model.transcribe.call_args.args[0]

    assert isinstance(audio_stream, BytesIO)
    assert audio_stream.getvalue() == flac_stt_input.audio_data


def test_transcribe_passes_correct_model_arguments(
    faster_whisper_adapter,
    faster_whisper_model,
    faster_whisper_result,
    flac_stt_input,
):
    faster_whisper_model.transcribe.return_value = faster_whisper_result

    faster_whisper_adapter.transcribe(flac_stt_input)

    _, kwargs = faster_whisper_model.transcribe.call_args

    assert kwargs == {
        "task": "transcribe",
        "beam_size": 5,
    }


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Transcription input validation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_transcribe_rejects_empty_audio(
    faster_whisper_adapter,
    faster_whisper_model,
):
    stt_input = STTInput(
        audio_data=b"",
        audio_format=AudioFormat.FLAC,
    )

    with pytest.raises(STTError, match="Audio data is empty"):
        faster_whisper_adapter.transcribe(stt_input)

    faster_whisper_model.transcribe.assert_not_called()


def test_transcribe_rejects_unsupported_audio_format(
    faster_whisper_adapter,
    faster_whisper_model,
):
    stt_input = STTInput(
        audio_data=b"some audio data",
        audio_format=AudioFormat.MP3,
    )

    with pytest.raises(STTError, match="Unsupported audio format"):
        faster_whisper_adapter.transcribe(stt_input)

    faster_whisper_model.transcribe.assert_not_called()


@pytest.mark.parametrize(
    "audio_data,audio_format",
    [
        # FLAC declared, but WAV data supplied.
        (
            b"RIFF" + b"\x00" * 4 + b"WAVE" + b"\x00" * 20,
            AudioFormat.FLAC,
        ),
        # WAV declared, but FLAC data supplied.
        (
            b"fLaC" + b"\x00" * 20,
            AudioFormat.WAV,
        ),
        # Invalid FLAC header.
        (
            b"NOTF" + b"\x00" * 20,
            AudioFormat.FLAC,
        ),
        # Invalid WAV header.
        (
            b"RIFF" + b"\x00" * 4 + b"XXXX" + b"\x00" * 20,
            AudioFormat.WAV,
        ),
        # WAV header is too short.
        (
            b"RIFF",
            AudioFormat.WAV,
        ),
    ],
)
def test_transcribe_rejects_mismatched_audio_data(
    faster_whisper_adapter,
    faster_whisper_model,
    audio_data,
    audio_format,
):
    stt_input = STTInput(
        audio_data=audio_data,
        audio_format=audio_format,
    )

    with pytest.raises(
        STTError,
        match="Audio data does not match the declared format",
    ):
        faster_whisper_adapter.transcribe(stt_input)

    faster_whisper_model.transcribe.assert_not_called()


def test_transcribe_accepts_rf64_header(
    faster_whisper_adapter,
    faster_whisper_model,
    faster_whisper_result,
):
    audio_data = b"RF64" + b"\x00" * 4 + b"WAVE" + b"\x00" * 20

    stt_input = STTInput(
        audio_data=audio_data,
        audio_format=AudioFormat.WAV,
    )

    faster_whisper_model.transcribe.return_value = faster_whisper_result

    result = faster_whisper_adapter.transcribe(stt_input)

    assert result.text == "Hello world."
    faster_whisper_model.transcribe.assert_called_once()


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Transcription errors
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_transcribe_wraps_model_exception(
    faster_whisper_adapter,
    faster_whisper_model,
    flac_stt_input,
):
    faster_whisper_model.transcribe.side_effect = RuntimeError("Model execution failed")

    with pytest.raises(
        STTError,
        match="Speech-to-text processing failed",
    ):
        faster_whisper_adapter.transcribe(flac_stt_input)


def test_transcribe_wraps_generator_exception(
    faster_whisper_adapter,
    faster_whisper_model,
    flac_stt_input,
):
    def failing_segments():
        yield type("Segment", (), {"text": "Partial text"})()
        raise RuntimeError("Segment generation failed")

    faster_whisper_model.transcribe.return_value = (
        failing_segments(),
        type("Info", (), {"language": "sv"})(),
    )

    with pytest.raises(
        STTError,
        match="Speech-to-text processing failed",
    ):
        faster_whisper_adapter.transcribe(flac_stt_input)
