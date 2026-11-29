from brain import get_reply
from recorder import loud_enough, record_audio, save_wav
from speaker import speak
from stt import transcribe_file
from tts import MAX_CHARACTERS

KEEP_RECORDINGS = False
EXIT_WORDS = {"exit", "goodbye", "see you later"}


def shorten_reply(text):
    if len(text) <= MAX_CHARACTERS:
        return text
    cut = text[:MAX_CHARACTERS]
    last_end = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if last_end > 0:
        return cut[: last_end + 1]
    return cut


def listen_once():
    recording = record_audio()
    if recording is None:
        return None

    if not loud_enough(recording):
        return None

    file_path = save_wav(recording)
    if file_path is None:
        return None

    text = transcribe_file(file_path)
    if not KEEP_RECORDINGS:
        file_path.unlink(missing_ok=True)
    return text


def main():
    print("RACHEL is ready.")
    print("Press Enter, then speak. Type 'quit' to stop.")
    previous_id = None

    while True:
        command = input("> ")
        if command.strip().lower() == "quit":
            break

        user_text = listen_once()
        if user_text is None:
            continue
        print(f"You said: {user_text}")
        bye = any(
            phrase in user_text.lower().strip(" .!?,")
            for phrase in ["goodbye", "exit", "see you later"])
        

        if bye:
            print("Goodbye.")
            break

        reply, previous_id = get_reply(user_text, previous_id)
        if reply is None:
            continue

        reply = shorten_reply(reply)
        print(f"Assistant: {reply}")
        speak(reply)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye.")