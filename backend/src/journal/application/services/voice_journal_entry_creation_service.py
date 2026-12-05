from src.journal.application.models.create_voice_entry_input import (
    CreateVoiceEntryInput,
)
from src.journal.application.models.stt_input import STTInput
from src.journal.application.models.stt_result import STTResult
from src.journal.application.ports.journal_entry_repository import JournalEntryRepository
from src.journal.application.ports.recording_storage import RecordingStorage
from src.journal.application.ports.stt_provider import STTProvider
from src.journal.domain.journal_entry import JournalEntry
from src.journal.domain.recording import Recording
from src.journal.domain.transcription import Transcription
from src.journal.domain.voice_contribution import VoiceContribution


class VoiceJournalEntryCreationService:
    """Coordinates the creation of a voice journal entry."""

    def __init__(
        self,
        journal_repository: JournalEntryRepository,
        recording_storage: RecordingStorage,
        stt_provider: STTProvider,
    ) -> None:
        self._journal_repository = journal_repository
        self._recording_storage = recording_storage
        self._stt_provider = stt_provider

    def create(self, input_data: CreateVoiceEntryInput) -> JournalEntry:
        """Create and persist a voice-based journal entry.

        @VoiceContribution

        Coordinates  transcription, domain object creation,
        and persistence of a voice contribution.
        """
        recording: Recording = Recording(
            duration_seconds=input_data.duration_seconds,
            sample_rate=input_data.sample_rate,
            channel_count=input_data.channel_count,
            audio_format=input_data.audio_format,
        )

        stt_input: STTInput = STTInput(
            audio_data=input_data.audio_data,
            audio_format=input_data.audio_format,
        )

        stt_result: STTResult = self._stt_provider.transcribe(stt_input)

        transcription: Transcription = Transcription.create_completed(
            transcription_language=stt_result.language,
            generated_text=stt_result.text,
            model_id=stt_result.model_id,
            model_version=stt_result.model_version,
        )

        contribution: VoiceContribution = VoiceContribution(
            recording=recording,
            transcription=transcription,
        )

        entry: JournalEntry = JournalEntry(
            title=input_data.title,
            folder_id=input_data.folder_id,
            contributions=[contribution],
        )

        self._recording_storage.save(recording, input_data.audio_data)
        self._journal_repository.create_entry(entry)

        return entry
