from typing import Protocol
from uuid import UUID

from src.journal.domain.journal import Journal


class JournalRepository(Protocol):
    """Defines persistence operations for journals"""

    def get_journals(self) -> list[Journal]:
        """Retrieve all journals."""
        ...

    def get_journal_by_id(self, journal_id: UUID) -> Journal | None:
        """Retrives a journal by its ID"""
        ...
