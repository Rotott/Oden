from io import BytesIO

import numpy as np
import pytest
import soundfile as sf

from src.infrastructure.audio.conversion.flac import (
    convert_pcm_to_flac,
    validate_convert_pcm_to_flac_parameters,
)


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# convert_pcm_to_flac
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
def test_convert_pcm_to_flac_returns_bytes():
    pcm_samples = np.array([0, 1000, -1000, 2000, -2000], dtype=np.int16)
    result: bytes = convert_pcm_to_flac(pcm_samples, sample_rate=16000)
    assert isinstance(result, bytes)
    assert len(result) > 0


def test_convert_pcm_to_flac_preserves_sample_rate():
    pcm_samples = np.array([0, 1000, -1000], dtype=np.int16)
    result: bytes = convert_pcm_to_flac(pcm_samples, sample_rate=48000)
    _, sample_rate = sf.read(BytesIO(result))
    assert sample_rate == 48000


def test_convert_pcm_to_flac_produces_valid_flac():
    pcm_samples = np.array([0, 1000, -1000, 2000, -2000], dtype=np.int16)
    result: bytes = convert_pcm_to_flac(pcm_samples, sample_rate=16000)
    decoded_samples, sample_rate = sf.read(
        BytesIO(result),
        dtype="int16",
    )

    assert sample_rate == 16000
    np.testing.assert_array_equal(decoded_samples, pcm_samples)


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# validate_convert_pcm_to_flac_parameters
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_validate_convert_pcm_to_flac_parameters_accepts_valid_input():
    pcm_samples = np.array([0, 1000, -1000], dtype=np.int16)
    result = validate_convert_pcm_to_flac_parameters(
        pcm_samples,
        sample_rate=16000,
    )

    assert result is True


def test_validate_convert_pcm_to_flac_parameters_accepts_mono_samples():
    pcm_samples = np.array([0, 1000, -1000], dtype=np.int16)
    assert validate_convert_pcm_to_flac_parameters(pcm_samples, 16000) is True


def test_validate_convert_pcm_to_flac_parameters_accepts_stereo_samples():
    pcm_samples = np.array(
        [[1000, -1000], [2000, -2000]],
        dtype=np.int16,
    )

    assert validate_convert_pcm_to_flac_parameters(pcm_samples, 16000) is True


def test_validate_convert_pcm_to_flac_parameters_rejects_non_positive_sample_rate():
    pcm_samples = np.array([0, 1000], dtype=np.int16)

    with pytest.raises(ValueError, match="Sample rate must be positive."):
        validate_convert_pcm_to_flac_parameters(pcm_samples, 0)

    with pytest.raises(ValueError, match="Sample rate must be positive."):
        validate_convert_pcm_to_flac_parameters(pcm_samples, -16000)


@pytest.mark.parametrize("shape", [(2, 2, 2), (1, 1, 1, 1)])
def test_validate_convert_pcm_to_flac_parameters_rejects_invalid_dimensions(shape):
    pcm_samples = np.zeros(shape, dtype=np.int16)

    with pytest.raises(
        ValueError,
        match="PCM samples must have one or two dimensions.",
    ):
        validate_convert_pcm_to_flac_parameters(pcm_samples, 16000)


def test_validate_convert_pcm_to_flac_parameters_rejects_empty_samples():
    pcm_samples = np.array([], dtype=np.int16)

    with pytest.raises(ValueError, match="PCM samples cannot be empty."):
        validate_convert_pcm_to_flac_parameters(pcm_samples, 16000)


# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*
# Input validation through convert_pcm_to_flac
# *-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*


def test_convert_pcm_to_flac_rejects_invalid_sample_rate():
    pcm_samples = np.array([0, 1000], dtype=np.int16)

    with pytest.raises(ValueError, match="Sample rate must be positive."):
        convert_pcm_to_flac(pcm_samples, sample_rate=0)


def test_convert_pcm_to_flac_rejects_empty_samples():
    pcm_samples = np.array([], dtype=np.int16)

    with pytest.raises(ValueError, match="PCM samples cannot be empty."):
        convert_pcm_to_flac(pcm_samples, sample_rate=16000)
