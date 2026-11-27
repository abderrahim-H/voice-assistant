import tts


class FakeError:
    def __init__(self, body):
        self.body = body


def test_clean_text_removes_spaces_at_the_ends():
    assert tts.clean_text("  Hello  ") == "Hello"


def test_clean_text_rejects_empty_text():
    assert tts.clean_text("   ") is None


def test_clean_text_rejects_text_over_the_limit():
    assert tts.clean_text("a" * (tts.MAX_CHARACTERS + 1)) is None


def test_clean_text_accepts_text_at_the_limit():
    text = "a" * tts.MAX_CHARACTERS
    assert tts.clean_text(text) == text


def test_error_message_from_nested_detail():
    error = FakeError({"detail": {"message": "bad key"}})
    assert tts.read_api_error_message(error) == "bad key"


def test_error_message_from_text_detail():
    error = FakeError({"detail": "something failed"})
    assert tts.read_api_error_message(error) == "something failed"


def test_error_message_when_body_is_not_a_dictionary():
    assert tts.read_api_error_message(FakeError("oops")) == "no message"


def test_error_message_when_there_is_no_body():
    assert tts.read_api_error_message(object()) == "no message"