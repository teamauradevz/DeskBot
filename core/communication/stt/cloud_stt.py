import os
import tempfile
import soundfile as sf
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class CloudSTT:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def transcribe(self, audio_np, sample_rate):
        # Save audio temporarily
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            sf.write(f.name, audio_np, sample_rate)
            wav_path = f.name

        with open(wav_path, "rb") as audio_file:
            transcript = self.client.audio.transcriptions.create(
                file=audio_file,
                model="gpt-4o-mini-transcribe"
            )

        return transcript.text.strip()
