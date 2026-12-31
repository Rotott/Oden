from dataclasses import dataclass
from uuid import UUID

from src.journal.application.models.dtos.folder_dto import FolderDTO
from src.journal.application.models.dtos.journal_entry_dto import (
    JournalEntryDTO,
)


@dataclass(frozen=True)
class JournalDTO:
    """Represents journal metadata and its organizational structure."""

    id: UUID
    name: str
    folders: tuple[FolderDTO, ...]
    unsorted_entries: tuple[JournalEntryDTO, ...]
