from dataclasses import dataclass
from uuid import UUID

from src.journal.application.models.dtos.journal_entry_dto import (
    JournalEntryDTO,
)


@dataclass(frozen=True)
class FolderDTO:
    """Represents folder metadata and its journal entries."""

    id: UUID
    name: str
    entries: tuple[JournalEntryDTO, ...]
