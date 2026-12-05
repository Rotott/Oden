from abc import ABC
from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4

from src.journal.domain.utils import utc_now


@dataclass
class BaseContribution(ABC):
    """Abstract base class for journal contributions."""

    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=utc_now)
