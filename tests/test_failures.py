import brain
import speaker
import stt


def test_brain_without_a_key_keeps_the_previous_id(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "your_gemini_key_here")
    reply, new_id = brain.get_reply("Hello", "previous-123")
    assert reply is None
    assert new_id == "previous-123"


def test_speaker_rejects_empty_text():
    assert speaker.speak("   ") is False


def test_transcribing_a_missing_file_returns_none(monkeypatch, tmp_path):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "fake_key_for_tests")
    assert stt.transcribe_file(tmp_path / "missing.wav") is None