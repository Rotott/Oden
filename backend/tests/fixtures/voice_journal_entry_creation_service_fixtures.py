from types import SimpleNamespace
from unittest.mock import create_autospec
from uuid import uuid4

import pytest

from src.journal.application.models.create_voice_entry_input import CreateVoiceEntryInput
from src.journal.application.ports.journal_entry_repository import JournalEntryRepository
from src.journal.application.ports.recording_storage import RecordingStorage
from src.journal.application.ports.stt_provider import STTProvider
from src.journal.application.services.voice_journal_entry_creation_service import VoiceJournalEntryCreationService
from src.journal.domain.language import SupportedSTTLanguage
from src.journal.domain.recording import AudioFormat


@pytest.fixture
def create_voice_entry_input():
    return CreateVoiceEntryInput(
        title="My voice journal entry",
        journal_id=uuid4(),
        folder_id=uuid4(),
        duration_seconds=10.5,
        sample_rate=16000,
        channel_count=1,
        audio_format=AudioFormat.FLAC,
        audio_data=b"fake-flac-audio-data",
    )


@pytest.fixture
def stt_result():
    return SimpleNamespace(
        language=SupportedSTTLanguage.ENGLISH.value,
        text="This is a test transcription.",
        model_id="test-model",
        model_version="1.0",
    )


@pytest.fixture
def journal_repository():
    return create_autospec(JournalEntryRepository, instance=True)


@pytest.fixture
def recording_storage():
    return create_autospec(RecordingStorage, instance=True)


@pytest.fixture
def stt_provider(stt_result):
    provider = create_autospec(STTProvider, instance=True)
    provider.transcribe.return_value = stt_result
    return provider


@pytest.fixture
def voice_journal_entry_creation_service(journal_repository, recording_storage, stt_provider):
    return VoiceJournalEntryCreationService(
        journal_repository=journal_repository,
        recording_storage=recording_storage,
        stt_provider=stt_provider,
    )
