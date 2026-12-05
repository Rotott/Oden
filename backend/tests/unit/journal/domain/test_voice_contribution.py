from datetime import datetime
from uuid import UUID, uuid4

from src.journal.domain.base_contribution import BaseContribution
from src.journal.domain.recording import Recording
from src.journal.domain.transcription import Transcription
from src.journal.domain.voice_contribution import VoiceContribution

# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Initialization and default values
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_voice_contribution_has_default_values(voice_contribution: VoiceContribution):
    assert isinstance(voice_contribution, BaseContribution)
    assert isinstance(voice_contribution, VoiceContribution)
    assert isinstance(voice_contribution.id, UUID)
    assert isinstance(voice_contribution.recording, Recording)

    assert voice_contribution.transcription is None
    assert isinstance(voice_contribution.created_at, datetime)


def test_voice_contribution_accepts_recording(
    voice_contribution: VoiceContribution, recording: Recording
):
    assert voice_contribution.recording is recording


def test_voice_contribution_accepts_transcription(
    voice_contribution_with_transcription,
    completed_transcription,
):
    assert voice_contribution_with_transcription.transcription is completed_transcription


def test_voice_contribution_accepts_custom_id(recording: Recording):
    custom_id = uuid4()

    contribution = VoiceContribution(
        id=custom_id,
        recording=recording,
    )

    assert contribution.id == custom_id


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# UUID generation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_each_voice_contribution_gets_unique_id(
    voice_contribution: VoiceContribution,
    recording: Recording,
):
    second = VoiceContribution(recording=recording)

    assert voice_contribution.id != second.id


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Transcription relationship
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_voice_contribution_can_exist_without_transcription(voice_contribution: VoiceContribution):
    assert voice_contribution.transcription is None


def test_voice_contribution_can_exist_with_transcription(
    voice_contribution_with_transcription,
):
    assert isinstance(
        voice_contribution_with_transcription.transcription,
        Transcription,
    )


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Timestamp generation
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_voice_contribution_created_at_is_datetime(voice_contribution: VoiceContribution):
    assert isinstance(voice_contribution.created_at, datetime)


def test_voice_contributions_have_independent_timestamps(
    voice_contribution: VoiceContribution,
    recording: Recording,
):
    second = VoiceContribution(recording=recording)

    assert voice_contribution.created_at is not second.created_at
