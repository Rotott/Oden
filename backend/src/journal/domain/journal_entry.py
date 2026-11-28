from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4

from backend.src.journal.domain.base_contribution import BaseContribution
from src.journal.domain.utils import utc_now


@dataclass
class JournalEntry:
    """Represents one logical journal entry."""

    id: UUID = field(default_factory=uuid4)
    title: str | None = None
    folder_id: UUID | None = None

    contributions: list[BaseContribution] = field(default_factory=list)

    created_at: datetime = field(default_factory=utc_now)
    updated_at: datetime = field(default_factory=utc_now)

    def add_contribution(self, contribution: BaseContribution) -> None:
        self.contributions.append(contribution)
        self.updated_at = utc_now()
