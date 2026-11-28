from unittest.mock import Mock

import pytest

from backend.src.journal.domain.base_contribution import BaseContribution
from src.journal.domain.journal_entry import JournalEntry


@pytest.fixture
def journal_entry() -> JournalEntry:
    """A fresh, empty journal entry."""
    return JournalEntry()


@pytest.fixture
def sample_contribution() -> BaseContribution:
    """Mock contribution for testing."""
    return Mock(spec=BaseContribution)


@pytest.fixture
def journal_entry_with_contribution(
    journal_entry: JournalEntry,
    sample_contribution: BaseContribution,
) -> JournalEntry:
    """A journal entry containing a contribution."""
    journal_entry.add_contribution(sample_contribution)
    return journal_entry
