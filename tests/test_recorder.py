import wave

import numpy as np

import recorder


def test_silence_is_not_loud_enough():
    silence = np.zeros((1000, 1), dtype=np.int16)
    assert recorder.loud_enough(silence) is False


def test_loud_sound_is_loud_enough():
    loud = np.full((1000, 1), recorder.MIN_PEAK + 1000, dtype=np.int16)
    assert recorder.loud_enough(loud) is True


def test_save_wav_writes_a_correct_header(tmp_path, monkeypatch):
    monkeypatch.setattr(recorder, "RECORDINGS_FOLDER", tmp_path)
    one_second = np.zeros((recorder.SAMPLE_RATE, 1), dtype=np.int16)

    path = recorder.save_wav(one_second)

    assert path is not None
    with wave.open(str(path), "rb") as wav_file:
        assert wav_file.getnchannels() == recorder.CHANNELS
        assert wav_file.getsampwidth() == 2
        assert wav_file.getframerate() == recorder.SAMPLE_RATE
        assert wav_file.getnframes() == recorder.SAMPLE_RATE