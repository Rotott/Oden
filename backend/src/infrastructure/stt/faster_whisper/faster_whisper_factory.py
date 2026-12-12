from faster_whisper import WhisperModel

from src.infrastructure.stt.faster_whisper.faster_whisper_adapter import (
    FasterWhisperAdapter,
)
from src.infrastructure.stt.faster_whisper.faster_whisper_config import (
    FasterWhisperConfig,
)


def create_faster_whisper_adapter(
    config: FasterWhisperConfig,
) -> FasterWhisperAdapter:
    model = WhisperModel(
        model_size_or_path=config.model_id,
        device=config.device,
        compute_type=config.compute_type,
        cpu_threads=config.cpu_threads,
        revision=config.revision,
    )

    return FasterWhisperAdapter(
        model=model,
        model_id=config.model_id,
        model_version=config.revision,
    )
