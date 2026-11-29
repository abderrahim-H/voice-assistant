import wave
from datetime import datetime
from pathlib import Path

import numpy as np
import sounddevice as sd

SAMPLE_RATE = 16000
CHANNELS = 1

MIN_PEAK = 300
RECORDINGS_FOLDER = Path("recordings")


def record_audio():
    recording = []

    def callback(indata, frames, time, status):
        if status:
            print(f"Recording status: {status}")
        recording.append(indata.copy())

    print("Recording started. Speak now...")
    print("Press Enter again to stop recording.")

    try:
        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="int16",
            callback=callback,
        ):
            input()

    except sd.PortAudioError as error:
        print(f"Error: could not use the microphone: {error}")
        return None

    if not recording:
        print("Error: no audio was recorded.")
        return None

    print("Recording finished.")
    return np.concatenate(recording, axis=0)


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