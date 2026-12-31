from uuid import UUID

from pydantic import BaseModel


class JournalEntryResponse(BaseModel):
    """HTTP representation of journal entry metadata."""

    id: UUID
    title: str | None
    folder_id: UUID | None
    
