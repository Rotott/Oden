from uuid import UUID

from pydantic import BaseModel

from src.api.schemas.journal.journal_entry_response import JournalEntryResponse


class FolderResponse(BaseModel):
    """HTTP representation of a folder."""

    id: UUID
    name: str
    entries: list[JournalEntryResponse]
