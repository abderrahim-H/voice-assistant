import httpx
import numpy as np
import sounddevice as sd
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError

from config import get_elevenlabs_key
from tts import MODEL_ID, VOICE_ID, clean_text, fail, read_api_error_message

PCM_FORMAT = "pcm_24000"
PCM_SAMPLE_RATE = 24000


def speak(text):
    """Say the text aloud and wait until it ends. Return True or False."""
    clean = clean_text(text)
    if clean is None:
        return False

    try:
        api_key = get_elevenlabs_key()
    except RuntimeError as error:
        fail(f"Configuration error: {error}")
        return False

    client = ElevenLabs(api_key=api_key, timeout=30)

    try:
        audio_stream = client.text_to_speech.convert(
            text=clean,
            voice_id=VOICE_ID,
            model_id=MODEL_ID,
            output_format=PCM_FORMAT,
        )
        audio_bytes = b"".join(audio_stream)
    except ApiError as error:
        status = getattr(error, "status_code", None)
        message = read_api_error_message(error)
        if status == 401:
            hint = "The API key is missing, invalid, or lacks a permission."
        elif status == 429:
            hint = "Too many requests. Wait and try again."
        else:
            hint = "The server rejected the request."
        fail(f"Error {status}: {hint} Server message: {message}")
        return False
    except httpx.TimeoutException:
        fail("Error: the request took too long (timeout).")
        return False
    except httpx.TransportError:
        fail("Error: could not connect. Check your internet.")
        return False

    audio_bytes = audio_bytes[: len(audio_bytes) - (len(audio_bytes) % 2)]
    if not audio_bytes:
        fail("Error: the audio is empty.")
        return False

    samples = np.frombuffer(audio_bytes, dtype=np.int16)

    try:
        sd.play(samples, samplerate=PCM_SAMPLE_RATE)
        sd.wait()
    except sd.PortAudioError as error:
        fail(f"Error: could not play the sound: {error}")
        return False

    return True