import os
import requests
import sounddevice as sd
import soundfile as sf
import io
from dotenv import load_dotenv
load_dotenv()


class CloudTTS:
    def __init__(self):
        self.api_key = os.getenv("ELEVENLABS_API_KEY")

        if not self.api_key:
            raise ValueError("ElevenLabs API key not found")

        self.voice_id = "WQz3clzUdMqvBf0jswZQ"  # Shizuka (stable)
        self.url = f"https://api.elevenlabs.io/v1/text-to-speech/{self.voice_id}"

        self.headers = {
            "xi-api-key": self.api_key,
            "Content-Type": "application/json"
        }

    def speak(self, text: str):
        payload = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.6,
                "similarity_boost": 0.75
            }
        }

        response = requests.post(
            self.url,
            json=payload,
            headers=self.headers,
            timeout=10
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"ElevenLabs error {response.status_code}: {response.text}"
            )

        audio_bytes = response.content

        # Play audio directly from memory (FAST)
        audio_buffer = io.BytesIO(audio_bytes)
        data, samplerate = sf.read(audio_buffer, dtype="float32")
        sd.play(data, samplerate)
        sd.wait()
