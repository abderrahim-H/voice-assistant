from recorder import loud_enough, record_audio, save_wav
from stt import transcribe_file


def main():
    print("Press Enter to record 5 seconds, or type 'quit' to stop.")
    while True:
        command = input("> ")
        if command.strip().lower() == "quit":
            break

        recording = record_audio()
        if recording is None:
            continue

        if not loud_enough(recording):
            continue

        file_path = save_wav(recording)
        if file_path is None:
            continue

        print(f"Saved: {file_path}")
        print("Sending the recording to ElevenLabs...")
        text = transcribe_file(file_path)
        if text is None:
            continue

        print(f"You said: {text}")


if __name__ == "__main__":
    main()