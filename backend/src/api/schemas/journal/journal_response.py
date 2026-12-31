from uuid import UUID

from pydantic import BaseModel

from src.api.schemas.journal.folder_response import FolderResponse
from src.api.schemas.journal.journal_entry_response import JournalEntryResponse


class JournalResponse(BaseModel):
    """HTTP representation of a journal."""

    id: UUID
    name: str
    folders: list[FolderResponse]
    unsorted_entries: list[JournalEntryResponse]
