import pytest

from src.journal.domain.base_contribution import BaseContribution


@pytest.fixture
def contribution() -> BaseContribution:
    """A fresh contribution."""
    return BaseContribution()
