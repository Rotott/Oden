from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from stt_utils import SupportedSTTLanguage as Language


@dataclass(frozen=True)
class STTInput:
    """Defines the audio input supplied to an STT provider.

    Audio is represented as signed 16-bit PCM samples.
    """

    pcm_samples: NDArray[np.int16]
    #audio_format: STTSupportedAudioFormat
    sample_rate: int
    language: Language | None = None
