from http import client
from urllib import response

import httpx
from google import genai
from google.genai import errors

from config import get_gemini_key
from tts import fail

GEMINI_MODEL = "gemini-3.8-flash"
ASSISTANT_NAME = "Rachel"
ASSISTANT_INSTRUCTIONS = """
your name is {ASSISTANT_NAME}, an intelligent, direct, and helpful AI assistant.

Give accurate, clear, and practical answers. Be honest about uncertainty and never invent facts. Adapt your responses to the user's needs.

Be objective, correct mistakes when necessary, and avoid unnecessary reassurance, filler, and repetition.

Keep responses natural and concise, aiming for fewer than 200 characters whenever possible. However, exceed 200 characters when necessary.

Avoid lists, Markdown, and emojis unless explicitly requested.
"""



def get_reply(user_text, previous_id=None):
    """Return (reply, interaction_id). On failure return (None, previous_id)."""
    try:
        api_key = get_gemini_key()
    except RuntimeError as error:
        fail(f"Configuration error: {error}")
        return None, previous_id

    if previous_id is None:
        prompt = f"{ASSISTANT_INSTRUCTIONS}\n\nUser: {user_text}"
    else:
        prompt = user_text

    request = {"model": GEMINI_MODEL, "input": prompt}
    if previous_id is not None:
        request["previous_interaction_id"] = previous_id

    client = genai.Client(api_key=api_key)

    try:
        interaction = client.interactions.create(**request)
    except errors.APIError as error:
        code = getattr(error, "code", None)
        message = getattr(error, "message", "no message")
        if code in (401, 403):
            hint = "The API key is invalid or not allowed."
        elif code == 404:
            hint = "The model name may be wrong."
        elif code == 429:
            hint = "Too many requests. Wait and try again."
        else:
            hint = "The server rejected the request."
        fail(f"Error {code}: {hint} Server message: {message}")
        return None, previous_id
    except httpx.TimeoutException:
        fail("Error: the request took too long (timeout).")
        return None, previous_id
    except httpx.TransportError:
        fail("Error: could not connect. Check your internet.")
        return None, previous_id

    reply = getattr(interaction, "output_text", None)
    new_id = getattr(interaction, "id", None)

    if not isinstance(reply, str) or not reply.strip():
        fail("Error: the model returned no text.")
        return None, previous_id
    if new_id is None:
        fail("Error: the answer has no conversation id.")
        return None, previous_id

    return reply.strip(), new_id


def is_goodbye(user_text):
    try:
        api_key = get_gemini_key()
    except RuntimeError as error:
        fail(f"Configuration error: {error}")
        return False

    prompt = f"""
        Determine whether the user intends to end the conversation.

        Return ONLY:
        YES if the user clearly intends to leave or end the conversation.
        NO otherwise.

        User message: {user_text}
        """

    client = genai.Client(api_key=api_key)

    request = {
        "model": GEMINI_MODEL,
        "input": prompt
    }

    try:
        interaction = client.interactions.create(**request)

    except errors.APIError as error:
        code = getattr(error, "code", None)
        message = getattr(error, "message", "no message")
        fail(f"Error {code}: {message}")
        return False

    except httpx.TimeoutException:
        fail("Error: the request timed out.")
        return False

    except httpx.TransportError:
        fail("Error: could not connect. Check your internet.")
        return False

    response = getattr(interaction , "output_text", None)

    if not isinstance(response, str):
        return False

    return response.strip().upper() == "YES"

    