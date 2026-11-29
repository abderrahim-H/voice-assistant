# RACHEL

<p align="center">
  <img src="media/rachel.png" alt="Rachel AI Voice Assistant" width="100%"/>
</p>

Your own AI-powered voice assistant: **Voice → Text → LLM → Speech**.

Rachel is a Python-based personal voice assistant that listens to your voice, understands your requests using Google Gemini, and responds naturally using ElevenLabs text-to-speech.

## How it works

1. :microphone: The user speaks into the microphone.
2. :keyboard: Audio is recorded and processed using <a href="https://python-sounddevice.readthedocs.io/" target="_blank">SoundDevice</a> and NumPy.
3. :speech_balloon: Speech is converted into text using <a href="https://elevenlabs.io/" target="_blank">ElevenLabs Scribe v2</a>.
4. :robot: The recognized text is sent to <a href="https://ai.google.dev/" target="_blank">Google Gemini</a> to generate an intelligent response.
5. :loudspeaker: The response is converted into natural speech using <a href="https://elevenlabs.io/" target="_blank">ElevenLabs Flash v2.5</a>.
6. :sound: The generated audio is played through the speakers using SoundDevice.

## Features

- Voice-based interaction.
- AI-powered conversational responses.
- Natural text-to-speech generation.
- Speech recognition using ElevenLabs.
- Conversation continuity using Gemini interaction IDs.
- Microphone silence detection.
- Automatic cleanup of temporary audio recordings.
- Modular Python architecture.

## Requirements

**Python 3.12**

Make sure you have the following API keys:

- <a href="https://elevenlabs.io/app/settings/api-keys" target="_blank">ElevenLabs API Key</a> (Speech-to-Text and Text-to-Speech access).
- <a href="https://aistudio.google.com/apikey" target="_blank">Google Gemini API Key</a>.

You also need:
- A working microphone.
- Speakers or headphones.
- An active internet connection.

## How to install

1. Clone the repository:

```bash
git clone https://github.com/abderrahim-H/voice-assistant.git
```

2. Navigate into the project directory:

```bash
cd voice-assistant
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment:

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

5. Install the requirements:

```bash
python -m pip install -r requirements.txt
```

6. Install the Google Gen AI SDK:

```bash
python -m pip install google-genai
```

7. Create a `.env` file in the root directory and add your API keys:

```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key
GEMINI_API_KEY=your_gemini_api_key
```

**Important:** Never upload your `.env` file or expose your API keys publicly.

## How to use

Run the assistant:

```bash
python main.py
```

Once started:

- Rachel will display `RACHEL is ready.`
- Press Enter to start recording.
- Speak into your microphone.
- Press Enter again to stop recording.
- Your speech will be transcribed into text.
- Gemini will generate a response.
- Rachel will speak the response aloud.
- You can continue the conversation.

To exit, type `quit` in the terminal or say "good