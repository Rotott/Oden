import pytest

from src.journal.domain.contribution import Contribution


@pytest.fixture
def contribution() -> Contribution:
    """A fresh contribution."""
    return Contribution()
