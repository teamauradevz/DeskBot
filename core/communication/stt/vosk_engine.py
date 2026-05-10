import json
import queue
import time
import numpy as np
import sounddevice as sd
from vosk import Model, KaldiRecognizer


class VoskSTT:
    def __init__(self, model_path, device=None):
        self.sample_rate = 16000
        self.device = device

        self.model = Model(model_path)
        self.recognizer = KaldiRecognizer(self.model, self.sample_rate)
        self.recognizer.SetWords(True)

        self.audio_queue = queue.Queue()

        # Silence detection config
        self.base_silence_sec = 1.8
        self.min_listen_sec = 1.5
        self.silence_threshold = 350
        self.max_silence_sec = 2.0

    def _adaptive_silence_limit(self, speech_duration):
        if speech_duration < 2.0:
            return 1.8
        elif speech_duration < 4.0:
            return 2.4
        else:
            return self.max_silence_sec


    def _audio_callback(self, indata, frames, time_info, status):
        if status:
            print(status)

        # indata is a CFFI buffer → convert explicitly
        audio_bytes = bytes(indata)

        # Feed Vosk
        self.audio_queue.put(audio_bytes)

        # Store audio for Whisper fallback (convert to numpy safely)
        audio_np = np.frombuffer(audio_bytes, dtype=np.int16)
        self.collected_audio.append(audio_np)

    def _is_silence(self, audio_bytes):
        audio_np = np.frombuffer(audio_bytes, dtype=np.int16)
        energy = np.sqrt(np.mean(audio_np ** 2))
        return energy < self.silence_threshold

    def listen_and_transcribe(self):
        print("🎙️ Listening...")

        start_time = time.time()
        speech_start_time = None

        self.collected_audio = []
        silence_start = None

        with sd.RawInputStream(
            samplerate=self.sample_rate,
            blocksize=4000,
            device=self.device,
            dtype="int16",
            channels=1,
            callback=self._audio_callback,
        ):
            while True:
                data = self.audio_queue.get()

                # Feed Vosk
                if self.recognizer.AcceptWaveform(data):
                    result = json.loads(self.recognizer.Result())
                    text = result.get("text", "").strip()

                    if text:
                        audio_np = self._get_collected_audio()
                        return text, audio_np

                # Silence detection
                current_time = time.time()
                elapsed = current_time - start_time

                # Detect first speech moment
                if not self._is_silence(data) and speech_start_time is None:
                    speech_start_time = current_time

                
                speech_duration = (
                    current_time - speech_start_time
                    if speech_start_time else 0.0
                )

                adaptive_silence = self._adaptive_silence_limit(speech_duration)

                if self._is_silence(data):
                    if elapsed < self.min_listen_sec:
                        silence_start = None
                    else:
                        if silence_start is None:
                            silence_start = current_time
                        elif current_time - silence_start > adaptive_silence:
                            break
                else:
                    silence_start = None


            
            final = json.loads(self.recognizer.FinalResult())
            text = final.get("text", "").strip()
            audio_np = self._get_collected_audio()

            return text, audio_np

    def _get_collected_audio(self):
        if not self.collected_audio:
            return np.array([], dtype=np.int16)

        audio_np = np.concatenate(self.collected_audio, axis=0)
        return audio_np.flatten()
