# tts_handler.py

import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Voice and model config
ELEVEN_API_KEY = os.getenv("ELEVENLABS_API_KEY")
VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "cgSgspJ2msm6clMCkdW9")  # Jessica
TTS_MODEL = "eleven_multilingual_v2"

def get_tts_audio(text: str) -> bytes:
    """
    Converts text to speech using ElevenLabs API.
    Returns audio content (as bytes) for playback in LiveKit.
    """
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVEN_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "model_id": TTS_MODEL,
        "voice_settings": {
            "stability": 0.50,
            "similarity_boost": 0.75,
            "use_speaker_boost": True,
            "style": 0.5,
            "speed": 0.91
        }
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.content  # MP3 or PCM depending on model config
    except requests.RequestException as e:
        print("ElevenLabs TTS error:", e)
        return b""
