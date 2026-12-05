from typing import Protocol
from uuid import UUID

from src.journal.domain.folder import Folder


class FolderRepository(Protocol):
    """Defines presistence operations for folders"""

    def create_folder(self, folder: Folder) -> Folder | None:
        """Creates a new empty folder"""
        ...

    def get_folder(self, folder_id: UUID) -> Folder | None:
        """Retrives a folder by its id"""
        ...

    def update_folder_data(self, updated_folder: Folder) -> Folder | None:
        """Updates folder specific data with a updated folder version"""
        ...
