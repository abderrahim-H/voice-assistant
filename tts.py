import os
from datetime import datetime
from pathlib import Path

import httpx
from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError

from config import get_elevenlabs_key

VOICE_ID = "pFZP5JQG7iQjIQuC4Bku"
MODEL_ID = "eleven_flash_v2_5"
OUTPUT_FORMAT = "mp3_44100_128"
OUTPUT_FOLDER = Path("audio_output")
MAX_CHARACTERS = 1000


def clean_text(text):
    text = text.strip()
    if not text:
        print("Error: the text is empty.")
        return None
    if len(text) > MAX_CHARACTERS:
        print(
            f"Error: the text has {len(text)} characters. "
            f"The limit is {MAX_CHARACTERS}."
        )
        return None
    return text


def fail(message, file_path=None):
    print(message)
    if file_path is not None:
        file_path.unlink(missing_ok=True)
    return None


def read_api_error_message(error):
    body = getattr(error, "body", None)
    if isinstance(body, dict):
        detail = body.get("detail")
        if isinstance(detail, dict):
            return str(detail.get("message", "no message"))
        if detail is not None:
            return str(detail)
    return "no message"


def text_to_audio_file(text):
    try:
        api_key = get_elevenlabs_key()
    except RuntimeError as error:
        return fail(f"Configuration error: {error}")

    client = ElevenLabs(api_key=api_key, timeout=30)
    file_name = datetime.now().strftime("speech_%Y%m%d_%H%M%S.mp3")
    file_path = OUTPUT_FOLDER / file_name

    try:
        OUTPUT_FOLDER.mkdir(exist_ok=True)
        audio_stream = client.text_to_speech.convert(
            text=text,
            voice_id=VOICE_ID,
            model_id=MODEL_ID,
            output_format=OUTPUT_FORMAT,
        )
        with open(file_path, "wb") as file:
            for chunk in audio_stream:
                file.write(chunk)
    except ApiError as error:
        status = getattr(error, "status_code", None)
        message = read_api_error_message(error)
        if status == 401:
            hint = "The API key is missing, invalid, or lacks a permission."
        elif status == 429:
            hint = "Too many requests. Wait and try again."
        else:
            hint = "The server rejected the request."
        return fail(
            f"Error {status}: {hint} Server message: {message}", file_path
        )
    except httpx.TimeoutException:
        return fail("Error: the request took too long (timeout).", file_path)
    except httpx.TransportError:
        return fail("Error: could not connect. Check your internet.", file_path)
    except OSError as error:
        return fail(f"Error: could not save the audio file: {error}", file_path)

    if file_path.stat().st_size == 0:
        return fail("Error: the audio file is empty.", file_path)

    return file_path


def play_audio_file(file_path):
    try:
        os.startfile(str(file_path))
    except OSError as error:
        print(f"Error: could not open the audio file: {error}")
        return False
    return True


def main():
    print("Type a sentence and press Enter. Type 'quit' to stop.")
    while True:
        text = input("> ")
        if text.strip().lower() == "quit":
            break

        clean = clean_text(text)
        if clean is None:
            continue

        print(f"Sending {len(clean)} characters to ElevenLabs...")
        file_path = text_to_audio_file(clean)
        if file_path is None:
            continue

        print(f"Saved: {file_path}")
        play_audio_file(file_path)


if __name__ == "__main__":
    main()
