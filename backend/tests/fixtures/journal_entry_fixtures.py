from unittest.mock import Mock

import pytest

from src.journal.domain.contribution import Contribution
from src.journal.domain.journal_entry import JournalEntry


@pytest.fixture
def journal_entry() -> JournalEntry:
    """A fresh, empty journal entry."""
    return JournalEntry()


@pytest.fixture
def sample_contribution() -> Contribution:
    """Mock contribution for testing."""
    return Mock(spec=Contribution)


@pytest.fixture
def journal_entry_with_contribution(
    journal_entry: JournalEntry,
    sample_contribution: Contribution,
) -> JournalEntry:
    """A journal entry containing a contribution."""
    journal_entry.add_contribution(sample_contribution)
    return journal_entry
