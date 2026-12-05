from typing import Protocol
from uuid import UUID

from src.journal.domain.journal_entry import JournalEntry


class JournalEntryRepository(Protocol):
    """Defines persistence operations for journal entries."""

    def create_entry(self, entry: JournalEntry) -> JournalEntry | None:
        """Persist a new journal entry."""
        ...

    def get_entry_by_ID(self, entry_id: UUID) -> JournalEntry | None:
        """Retrieve a journal entry by its ID."""
        ...

    def update_entry(self, entry: JournalEntry) -> None:
        """Persist changes to an existing journal entry."""
        ...

    def delete_entry(self, entry_id: UUID) -> None:
        """Delete a journal entry."""
        ...
