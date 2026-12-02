from dataclasses import dataclass
from uuid import UUID

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class CreateVoiceEntryInput:
    """Input required to create a voice journal entry."""

    pcm_samples: NDArray[np.int16]
    sample_rate: int
    channel_count: int
    duration_seconds: float
    journal_id: UUID
    folder_id: UUID
    title: str | None = None
