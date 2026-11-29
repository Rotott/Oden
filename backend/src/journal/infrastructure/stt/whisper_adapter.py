from src.journal.application.models.stt_input import STTInput
from src.journal.application.models.stt_result import STTResult
from src.journal.application.ports.stt_provider import STTError, STTProvider


class WhisperAdapter(STTProvider):
    """Adapts a Whisper implementation to ODEN's STT interface."""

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
            # TODO Placeholder -> Replace this call with actual API call.
            model_result = self._model.transcribe(
                pcm_samples=audio.pcm_samples,
                sample_rate=audio.sample_rate,
                language=audio.language,
            )

            return STTResult(
                text=model_result.text,
                language=model_result.language,
                model_id=self._model_id,
                model_version=self._model_version,
            )

        except Exception as exc:
            raise STTError("Speech-to-text processing failed.") from exc
