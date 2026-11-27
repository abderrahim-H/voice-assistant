from main import shorten_reply
from tts import MAX_CHARACTERS


def test_short_reply_is_unchanged():
    assert shorten_reply("Short answer.") == "Short answer."


def test_long_reply_is_cut_at_a_sentence_end():
    text = "This is a sentence. " * 101
    result = shorten_reply(text)
    assert len(result) <= MAX_CHARACTERS
    assert result.endswith(".")


def test_long_text_without_sentences_is_cut_hard():
    assert len(shorten_reply("a" * 1000)) == MAX_CHARACTERS