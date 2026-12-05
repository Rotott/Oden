from unittest.mock import Mock

import pytest

from src.journal.application.models.stt_input import STTInput
from src.journal.domain.journal_entry import JournalEntry
from src.journal.domain.recording import Recording
from src.journal.domain.transcription import (
    Transcription,
    TranscriptionStatus,
)
from src.journal.domain.voice_contribution import VoiceContribution


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Journal entry creation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_returns_journal_entry(voice_journal_entry_creation_service, create_voice_entry_input):
    result = voice_journal_entry_creation_service.create(create_voice_entry_input)
    assert isinstance(result, JournalEntry)


def test_create_uses_input_title_and_folder_id(voice_journal_entry_creation_service, create_voice_entry_input):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    assert result.title == create_voice_entry_input.title
    assert result.folder_id == create_voice_entry_input.folder_id


def test_create_adds_voice_contribution(voice_journal_entry_creation_service, create_voice_entry_input):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    assert len(result.contributions) == 1
    assert isinstance(result.contributions[0], VoiceContribution)


def test_create_adds_recording_to_voice_contribution(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    contribution = result.contributions[0]
    assert isinstance(contribution.recording, Recording)
    assert contribution.recording.duration_seconds == create_voice_entry_input.duration_seconds
    assert contribution.recording.sample_rate == create_voice_entry_input.sample_rate
    assert contribution.recording.channel_count == create_voice_entry_input.channel_count
    assert contribution.recording.audio_format == create_voice_entry_input.audio_format


def test_create_adds_completed_transcription(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    stt_result,
):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    transcription = result.contributions[0].transcription
    assert isinstance(transcription, Transcription)
    assert transcription.status == TranscriptionStatus.COMPLETED
    assert transcription.transcription_language == stt_result.language
    assert transcription.transcribed_text == stt_result.text
    assert transcription.model_id == stt_result.model_id
    assert transcription.model_version == stt_result.model_version


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# STT provider interaction
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_calls_stt_provider(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    stt_provider,
):
    voice_journal_entry_creation_service.create(create_voice_entry_input)
    stt_provider.transcribe.assert_called_once()


def test_create_passes_correct_stt_input(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    stt_provider,
):
    voice_journal_entry_creation_service.create(create_voice_entry_input)
    stt_input = stt_provider.transcribe.call_args.args[0]
    assert isinstance(stt_input, STTInput)
    assert stt_input.audio_data == create_voice_entry_input.audio_data
    assert stt_input.audio_format == create_voice_entry_input.audio_format


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Recording storage interaction
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_saves_recording(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    recording_storage,
):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    recording = result.contributions[0].recording
    recording_storage.save.assert_called_once_with(
        recording,
        create_voice_entry_input.audio_data,
    )


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Journal repository interaction
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_persists_journal_entry(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    journal_repository,
):
    result = voice_journal_entry_creation_service.create(create_voice_entry_input)
    journal_repository.create_entry.assert_called_once_with(result)


def test_create_returns_persisted_journal_entry(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    journal_repository,
):
    result: JournalEntry = voice_journal_entry_creation_service.create(create_voice_entry_input)
    persisted_entry = journal_repository.create_entry.call_args.args[0]
    assert result is persisted_entry


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Dependency interaction order
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_calls_dependencies_in_correct_order(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    stt_provider,
    recording_storage,
    journal_repository,
):
    parent = Mock()
    parent.attach_mock(stt_provider, "stt_provider")
    parent.attach_mock(recording_storage, "recording_storage")
    parent.attach_mock(journal_repository, "journal_repository")

    voice_journal_entry_creation_service.create(create_voice_entry_input)

    assert [item[0] for item in parent.mock_calls] == [
        "stt_provider.transcribe",
        "recording_storage.save",
        "journal_repository.create_entry",
    ]


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Failure propagation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_create_propagates_stt_provider_error(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    stt_provider,
    recording_storage,
    journal_repository,
):
    stt_provider.transcribe.side_effect = RuntimeError("STT provider failed.")

    with pytest.raises(RuntimeError, match="STT provider failed."):
        voice_journal_entry_creation_service.create(create_voice_entry_input)

    recording_storage.save.assert_not_called()
    journal_repository.create_entry.assert_not_called()


def test_create_propagates_recording_storage_error(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    recording_storage,
    journal_repository,
):
    recording_storage.save.side_effect = OSError("Audio storage failed.")

    with pytest.raises(OSError, match="Audio storage failed."):
        voice_journal_entry_creation_service.create(create_voice_entry_input)

    journal_repository.create_entry.assert_not_called()


def test_create_propagates_journal_repository_error(
    voice_journal_entry_creation_service,
    create_voice_entry_input,
    journal_repository,
):
    journal_repository.create_entry.side_effect = RuntimeError("Journal repository failed.")

    with pytest.raises(RuntimeError, match="Journal repository failed."):
        voice_journal_entry_creation_service.create(create_voice_entry_input)
