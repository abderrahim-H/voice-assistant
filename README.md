# voice-assistant
# Rachel — AI Voice Assistant

A modular, Python-based AI voice assistant that listens to your voice, converts speech into text, generates intelligent responses using Google Gemini, and speaks back using ElevenLabs.

Rachel combines speech recognition, conversational AI, and speech synthesis into one continuous voice interaction pipeline.

---

## Overview

Rachel follows a modular architecture in which each component handles a specific responsibility.

The main interaction pipeline:

**Speech Input → Audio Recording → Speech-to-Text → AI Processing → Text-to-Speech → Audio Output**

1. **Speech Input:** Captures audio through the microphone.
2. **Audio Recording:** Records and processes microphone input.
3. **Speech-to-Text (STT):** Converts spoken words into text using ElevenLabs Scribe.
4. **AI Processing:** Sends the recognized text to Google Gemini to generate a response.
5. **Text-to-Speech (TTS):** Converts the generated response into speech using ElevenLabs.
6. **Audio Output:** Plays the generated audio through the speakers.

## Project Structure

voice-assistant/
│
├── main.py              # Main application and interaction loop
├── recorder.py          # Microphone recording and audio processing
├── stt.py               # Speech-to-text using ElevenLabs
├── brain.py             # AI response generation using Gemini
├── speaker.py           # Generates and plays spoken responses
├── tts.py               # Text-to-speech utilities and configuration
├── config.py            # API key management
│
├── chat.py              # Text-based conversation interface
│
├── api_test.py          # API connectivity testing
├── api_list.py          # API-related utilities
├── api_post.py          # API POST request example
│
├── check_gemini.py      # Gemini API testing
├── check_elevenlabs.py  # ElevenLabs API testing
│
├── requirements.txt     # Python dependencies
├── .gitignore
│
├── tests/               # Project tests
└── .vscode/             # VS Code configuration
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/abderrahim-H/voice-assistant.git
```

Navigate into the project directory:

```bash
cd voice-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Install the Google Gen AI SDK if it is not already installed:

```bash
python -m pip install google-genai
```

### 4. Configure API keys

Create a `.env` file in the project's root directory.

You can use `.env.example` as a template.

Add your API credentials:

```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Obtain your API keys from:

- [Google AI Studio](https://aistudio.google.com/)
- [ElevenLabs](https://elevenlabs.io/)

**Important:** Never upload your `.env` file or expose your API keys publicly.

### 5. Run the assistant

Start Rachel using:

```bash
python main.py
```

---

## How to Use

1. Run `main.py`.
2. Press Enter to start the recording process.
3. Speak into your microphone.
4. Press Enter again to stop recording.
5. Rachel transcribes your speech.
6. Gemini generates a response.
7. Rachel speaks the response aloud.
8. Repeat to continue the conversation.

To exit, say "exit", "goodbye", or "see you later", or type `quit` in the terminal.

---

## Configuration

Several settings can be customized through the project's Python modules.

### Speech Recognition

Located in `stt.py`:

```python
STT_MODEL_ID = "scribe_v2"
LANGUAGE_CODE = "eng"
```

### AI Model

Located in `brain.py`:

```python
GEMINI_MODEL = "gemini-3.8-flash"
```

### Text-to-Speech

Located in `tts.py`:

```python
MODEL_ID = "eleven_flash_v2_5"
```

The voice ID can also be changed in `tts.py`.

---

## Testing

The project includes a `tests/` directory for testing individual components.

Run the test suite using:

```bash
python -m pytest -v
```

---

## Error Handling

The project includes handling for several common problems:

- Invalid or missing API credentials.
- API permission errors.
- Rate limits.
- Network connectivity failures.
- Request timeouts.
- Empty or silent audio recordings.
- Audio playback failures.

Some failures may originate from external API availability rather than the application itself.

---

## Security

API credentials are loaded from environment variables using `python-dotenv`.

Keep your `.env` file private.

Do not commit:
- API keys.
- Authentication tokens.
- Private credentials.
- Virtual environments.

---

## Project Goals

This project is an exploration of Python development, API integration, audio processing, and conversational AI.

Its main goal is to build a functional voice assistant through modular software design while understanding how the individual technologies interact.

---

## Author

**Abderrahim**

GitHub: [@abderrahim-H](https://github.com/abderrahim-H)

Project: [Rachel — Voice Assistant](https://github.com/abderrahim-H/voice-assistant)

---

*Built with Python, Google Gemini, and ElevenLabs.*