from typing import Protocol
from uuid import UUID

from src.journal.domain.journal import Journal


class JournalEntryRepository(Protocol):
    """Defines persistence operations for journals"""


def get_journal_by_id(self, journal_id: UUID) -> Journal | None:
    """Retrives a journal by its ID"""
    ...
