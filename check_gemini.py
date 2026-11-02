from google import genai

from config import get_gemini_key

GEMINI_MODEL = "gemini-3.8-flash"


def main():
    api_key = get_gemini_key()
    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model=GEMINI_MODEL,
        input="Say hello in five words.",
    )
    print(interaction.output_text)


if __name__ == "__main__":
    main()