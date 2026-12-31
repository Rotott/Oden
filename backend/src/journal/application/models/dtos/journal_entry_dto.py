from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class JournalEntryDTO:
    """Represents journal entry metadata exposed outside the domain."""

    id: UUID
    title: str | None
    folder_id: UUID | None
  
