from datetime import datetime
from uuid import UUID, uuid4

from backend.src.journal.domain.base_contribution import BaseContribution


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Initialization and default values
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_contribution_has_default_values(contribution):
    assert isinstance(contribution.id, UUID)
    assert isinstance(contribution.created_at, datetime)


def test_contribution_accepts_custom_id():
    custom_id = uuid4()

    contribution = BaseContribution(id=custom_id)

    assert contribution.id == custom_id


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# UUID generation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_each_contribution_gets_unique_id():
    first = BaseContribution()
    second = BaseContribution()

    assert first.id != second.id


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Timestamp generation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_contribution_created_at_is_datetime(contribution):
    assert isinstance(contribution.created_at, datetime)


def test_contributions_have_independent_timestamps():
    first = BaseContribution()
    second = BaseContribution()

    assert first.created_at is not second.created_at
