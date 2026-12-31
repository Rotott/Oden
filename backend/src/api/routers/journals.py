from typing import Annotated

from fastapi import APIRouter, Depends

from src.api.dependencies.journal import get_journal_service
from src.api.schemas.journal.journal_response import JournalResponse
from src.journal.application.models.dtos.journal_dto import JournalDTO
from src.journal.application.services.journal_service import JournalService

router = APIRouter(
    prefix="/journals",
    tags=["Journals"],
)


@router.get(
    "",
    summary="Retrieve all journals",
    response_model=list[JournalResponse],
)
def get_journals(
    service: Annotated[
        JournalService,
        Depends(get_journal_service),
    ],
) -> list[JournalDTO]:
    return service.get_journals()
