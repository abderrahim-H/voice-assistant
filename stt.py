import httpx
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError

from config import get_elevenlabs_key
from tts import fail, read_api_error_message

STT_MODEL_ID = "scribe_v2"
LANGUAGE_CODE = "eng"


def transcribe_file(file_path):
    try:
        api_key = get_elevenlabs_key()
    except RuntimeError as error:
        return fail(f"Configuration error: {error}")

    client = ElevenLabs(api_key=api_key, timeout=60)

    try:
        with open(file_path, "rb") as audio_file:
            result = client.speech_to_text.convert(
                file=audio_file,
                model_id=STT_MODEL_ID,
                language_code=LANGUAGE_CODE,
                tag_audio_events=False,
            )
    except ApiError as error:
        status = getattr(error, "status_code", None)
        message = read_api_error_message(error)
        if status == 401:
            hint = "The API key is missing, invalid, or lacks a permission."
        elif status == 429:
            hint = "Too many requests. Wait and try again."
        else:
            hint = "The server rejected the request."
        return fail(f"Error {status}: {hint} Server message: {message}")
    except httpx.TimeoutException:
        return fail("Error: the request took too long (timeout).")
    except httpx.TransportError:
        return fail("Error: could not connect. Check your internet.")
    except OSError as error:
        return fail(f"Error: could not read the recording: {error}")

    text = getattr(result, "text", None)
    if not isinstance(text, str):
        return fail(
            f"Error: the answer has no text (got {type(result).__name__})."
        )

    text = text.strip()
    if not text:
        return fail("No speech was recognized. Try again, closer to the microphone.")
    return text