import wave
from datetime import datetime
from pathlib import Path

import numpy as np
import sounddevice as sd

SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 1000
MIN_PEAK = 300
RECORDINGS_FOLDER = Path("recordings")


def record_audio(seconds=RECORD_SECONDS):
    frames = int(seconds * SAMPLE_RATE)
    print(f"Recording for {seconds} seconds. Speak now...")
    try:
        recording = sd.rec(
            frames,
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="int16",
        )
        sd.wait()
    except sd.PortAudioError as error:
        print(f"Error: could not use the microphone: {error}")
        return None
    print("Recording finished.")
    return recording


def loud_enough(recording):
    peak = int(np.abs(recording.astype(np.int32)).max())
    print(f"Loudest sample: {peak} (minimum: {MIN_PEAK})")
    if peak < MIN_PEAK:
        print("Error: the recording is almost silent. Check your microphone.")
        return False
    return True


def save_wav(recording):
    file_name = datetime.now().strftime("recording_%Y%m%d_%H%M%S.wav")
    file_path = RECORDINGS_FOLDER / file_name
    try:
        RECORDINGS_FOLDER.mkdir(exist_ok=True)
        with wave.open(str(file_path), "wb") as wav_file:
            wav_file.setnchannels(CHANNELS)
            wav_file.setsampwidth(2)
            wav_file.setframerate(SAMPLE_RATE)
            wav_file.writeframes(recording.tobytes())
    except OSError as error:
        print(f"Error: could not save the recording: {error}")
        file_path.unlink(missing_ok=True)
        return None
    return file_path