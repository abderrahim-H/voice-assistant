import os

from dotenv import load_dotenv

load_dotenv()


def get_elevenlabs_key():
    key = os.getenv("ELEVENLABS_API_KEY")
    if not key or key == "your_api_key_here":
        raise RuntimeError(
            "ELEVENLABS_API_KEY is missing. Put your key in the .env file."
        )
    return key
def get_gemini_key():
    gemini_key=os.getenv("GEMINI_API_KEY")
    if not gemini_key or gemini_key =="your_gemini_key_here":
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Put your key in the .env file."
        )
    return gemini_key