from src.journal.application.models.stt_input import STTInput
from src.journal.application.models.stt_result import STTResult
from src.journal.application.ports.stt_provider import STTError, STTProvider
from src.journal.domain.recording import AudioFormat


class FasterWhisperAdapter(STTProvider):
    """Adapts a Whisper implementation to ODEN's STT interface.""" #TODO upd. docs (refactor: WhisperAdapter-->FasterWhisperAdapter)

    def __init__(
        self,
        model,
        model_id: str,
        model_version: str,
    ) -> None:
        self._model = model
        self._model_id = model_id
        self._model_version = model_version

    def transcribe(self, audio: STTInput) -> STTResult:
        try:
            # TODO Placeholder -> Replace this call with actual convertions and API call.
            pcm_samples = self.decode_audio(
                audio.audio_data,
                audio.audio_format,
            )

            model_result = self._model.transcribe(
                pcm_samples=pcm_samples,
            )

            return STTResult(
                text=model_result.text,
                language=model_result.language,
                model_id=self._model_id,
                model_version=self._model_version,
            )

        except Exception as exc:
            raise STTError("Speech-to-text processing failed.") from exc

    def decode_audio(self, audio: bytes, audio_format: AudioFormat) -> bytes | None:
        # Return needs   update, set to None for passing pyright, update this when implemented
        pass
