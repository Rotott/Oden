from src.journal.application.models.dtos.folder_dto import FolderDTO
from src.journal.application.models.dtos.journal_dto import JournalDTO
from src.journal.application.models.dtos.journal_entry_dto import JournalEntryDTO
from src.journal.application.ports.journal_repository import JournalRepository
from src.journal.domain.folder import Folder
from src.journal.domain.journal import Journal
from src.journal.domain.journal_entry import JournalEntry


class JournalService:
    def __init__(self, journal_repository: JournalRepository):
        self.journal_repository = journal_repository

    def get_journals(self) -> list[JournalDTO]:
        """Retrieve all journals with their organizational structure."""

        journals: list[Journal] = self.journal_repository.get_journals()

        return [self._to_dto(journal) for journal in journals]

    @staticmethod  # todo/tbd extract from this file?
    def _to_dto(journal: Journal) -> JournalDTO:
        return JournalDTO(
            id=journal.id,
            name=journal.name,
            folders=tuple(JournalService._folder_to_dto(folder) for folder in journal.folders),
            unsorted_entries=tuple(JournalService._entry_to_dto(entry) for entry in journal.unsorted_entries),
        )

    @staticmethod  # todo/tbd extract from this file?
    def _folder_to_dto(folder: Folder) -> FolderDTO:
        return FolderDTO(
            id=folder.id,
            name=folder.name,
            entries=tuple(JournalService._entry_to_dto(entry) for entry in folder.entries),
        )

    @staticmethod  # todo/tbd extract from this file?
    def _entry_to_dto(entry: JournalEntry) -> JournalEntryDTO:
        return JournalEntryDTO(
            id=entry.id,
            title=entry.title,
            folder_id=entry.folder_id,
            created_at=entry.created_at,
            updated_at=entry.updated_at,
        )
