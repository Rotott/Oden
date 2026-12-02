import logging

from src.infrastructure.audio.conversion.flac import convert_pcm_to_flac
from src.journal.application.models.create_voice_entry_input import (
    CreateVoiceEntryInput,
)
from src.journal.application.models.stt_input import STTInput
from src.journal.application.ports.journal_entry_repository import JournalEntryRepository
from src.journal.application.ports.recording_storage import RecordingStorage
from src.journal.application.ports.stt_provider import STTProvider
from src.journal.domain.journal_entry import JournalEntry
from src.journal.domain.recording import AudioFormat, Recording
from src.journal.domain.transcription import Transcription
from src.journal.domain.voice_contribution import VoiceContribution

logger = logging.getLogger(__name__)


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
        """
        Creates a voice-based journal entry.

         @VoiceContribution
         @module: voice_journal_entry_creation_service.py

         Coordinates audio conversion, transcription, domain object creation,
         and persistence of a voice contribution.

         Flow:
             1. Converts incoming PCM audio into FLAC.
             2. Creates the recording metadata.
             3. Transcribes the audio.
             4. Creates the transcription domain object.
             5. Creates the voice contribution and journal entry.
             6. Persists audio and journal metadata.

        """
        match  STTProvider.STTInput.STTSupportedAudioFormat:
            case STTSupportedAudioFormat.FLAC:
                flac_STTProvider()
            case STTSupportedAudioFormat.PCM:
                pcm_STTProvider() 
            case _:
                #Error

        audio_data: bytes = convert_pcm_to_flac(
            pcm_samples=input_data.pcm_samples,
            sample_rate=input_data.sample_rate,
        )

        recording = Recording(
            duration_seconds=input_data.duration_seconds,
            sample_rate=input_data.sample_rate,
            channel_count=input_data.channel_count,
            audio_format=AudioFormat.FLAC,
        )

        stt_input = STTInput(
            audio_data=audio_data,
            sample_rate=input_data.sample_rate,
        )
        stt_result = self._stt_provider.transcribe(stt_input)

        transcription = Transcription(
            transcription_language=stt_result.language,
        )
        transcription.complete(
            generated_text=stt_result.text,
            model_name=stt_result.model_name,
            model_version=stt_result.model_version,
        )

        contribution = VoiceContribution(
            recording=recording,
            transcription=transcription,
        )

        entry = JournalEntry(
            title=input_data.title,
            folder_id=input_data.folder_id,
            contributions=[contribution],
        )

        try:
            self._recording_storage.save(recording, audio_data)
            self._journal_repository.create_entry(entry)
        except Exception:
            print(
                "placeholder for exception cathing/handleing "
                "/backend/src/journal/application/services/voice_journal_entry_creation_service.py"
            )

        return entry


  
       