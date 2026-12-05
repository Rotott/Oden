from io import BytesIO

import numpy as np
import soundfile as sf
from numpy.typing import NDArray

from src.journal.domain.recording import AudioFormat


def convert_pcm_to_flac(
    pcm_samples: NDArray[np.int16],
    sample_rate: int,
) -> bytes:
    """Encode signed 16-bit PCM samples as FLAC bytes."""

    validate_convert_pcm_to_flac_parameters(pcm_samples, sample_rate)
    buffer = BytesIO()

    sf.write(
        buffer,
        pcm_samples,
        samplerate=sample_rate,
        format=AudioFormat.FLAC.value,
        subtype="PCM_16",
    )

    return buffer.getvalue()


def validate_convert_pcm_to_flac_parameters(pcm_samples: NDArray[np.int16], sample_rate: int) -> bool:
    if sample_rate <= 0:
        raise ValueError("Sample rate must be positive.")

    if pcm_samples.ndim not in (1, 2):
        raise ValueError("PCM samples must have one or two dimensions.")

    if pcm_samples.size == 0:
        raise ValueError("PCM samples cannot be empty.")

    return True
