import subprocess
import tempfile
import os

class OfflineTTS:
    def __init__(self):
        self.piper_path = "tools/piper/piper.exe"
        self.voice_path = "models/tts/en_US-lessac-medium.onnx"

    def speak(self, text: str):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
            wav_path = f.name

        cmd = [
            self.piper_path,
            "--model", self.voice_path,
            "--output_file", wav_path
        ]

        subprocess.run(
            cmd,
            input=text.encode("utf-8"),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        os.system(f'start {wav_path}')  # Windows playback
