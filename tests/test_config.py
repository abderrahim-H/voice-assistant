import pytest

import config


def test_missing_elevenlabs_key_raises(monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        config.get_elevenlabs_key()


def test_placeholder_elevenlabs_key_raises(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "your_api_key_here")
    with pytest.raises(RuntimeError):
        config.get_elevenlabs_key()


def test_elevenlabs_key_is_returned(monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "fake_key_for_tests")
    assert config.get_elevenlabs_key() == "fake_key_for_tests"


def test_missing_gemini_key_raises(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        config.get_gemini_key()


def test_placeholder_gemini_key_raises(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "your_gemini_key_here")
    with pytest.raises(RuntimeError):
        config.get_gemini_key()


def test_gemini_key_is_returned(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "fake_key_for_tests")
    assert config.get_gemini_key() == "fake_key_for_tests"