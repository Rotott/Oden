from dataclasses import dataclass


@dataclass(frozen=True)
class FasterWhisperConfig:
    model_id: str = "KBLab/kb-whisper-small"
    revision: str = "main"
    device: str = "cpu"
    compute_type: str = "int8"
    cpu_threads: int = 4
