from typing import Annotated, cast

from fastapi import Depends, HTTPException, Request

from src.journal.application.ports.journal_repository import (
    JournalRepository,
)
from src.journal.application.services.journal_service import JournalService


def get_journal_repository(request: Request) -> JournalRepository:
    repository = getattr(request.app.state, "journal_repository", None)

    if repository is None:
        raise HTTPException(
            status_code=503,
            detail="Journal repository is not configured.",
        )

    return cast(JournalRepository, repository)


def get_journal_service(
    repository: Annotated[
        JournalRepository,
        Depends(get_journal_repository),
    ],
) -> JournalService:
    return JournalService(repository)
