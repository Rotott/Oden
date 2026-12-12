from io import BytesIO

from faster_whisper import WhisperModel

from src.journal.application.models.stt_input import STTInput
from src.journal.application.models.stt_result import STTResult
from src.journal.application.ports.stt_provider import STTError, STTProvider
from src.journal.domain.language import to_supported_language
from src.journal.domain.recording import AudioFormat


class FasterWhisperAdapter(STTProvider):
    """Adapts faster-whisper to ODEN's STT interface."""

    def __init__(
        self,
        model: WhisperModel,  # todo look into the "multilingual":
        # Perform language detection on every segment." in WhisperModel.transcribe
        model_id: str,
        model_version: str,
    ) -> None:
        self._model = model
        self._model_id = model_id
        self._model_version = model_version

    def transcribe(self, audio: STTInput) -> STTResult:
        """
        Transcribes audio using the faster-whisper model.

        Expects the input audio data to contain encoded audio in either
        FLAC or WAV format. Raw PCM audio is not supported by this
        implementation.
        """

        self.validate_transcription_input(audio)

        try:
            audio_stream = BytesIO(audio.audio_data)

            segments, info = self._model.transcribe(
                audio_stream,
                task="transcribe",
                beam_size=5,
            )

            # faster-whisper returns a generator.
            text = "".join(segment.text for segment in segments).strip()

            return STTResult(
                text=text,
                language=to_supported_language(info.language),
                model_id=self._model_id,
                model_version=self._model_version,
            )

        except Exception as exc:
            raise STTError("Speech-to-text processing failed.") from exc

    def validate_transcription_input(self, audio: STTInput) -> None:
        """Validates the declared audio format against the encoded data."""

        if not audio.audio_data:
            raise STTError("Audio data is empty.")

        is_valid_encoding: bool

        match audio.audio_format:
            case AudioFormat.FLAC:
                is_valid_encoding = audio.audio_data.startswith(b"fLaC")

            case AudioFormat.WAV:
                is_valid_encoding = (
                    len(audio.audio_data) >= 12
                    and audio.audio_data[0:4] in {b"RIFF", b"RF64"}
                    and audio.audio_data[8:12] == b"WAVE"
                )

            case _:
                raise STTError(f"Unsupported audio format: {audio.audio_format.value}")

        if not is_valid_encoding:
            raise STTError(f"Audio data does not match the declared format: {audio.audio_format.value}")
