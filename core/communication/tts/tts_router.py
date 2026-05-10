import socket

class TTSRouter:
    def __init__(self, cloud_tts, offline_tts):
        self.cloud = cloud_tts
        self.offline = offline_tts

    def internet_available(self, timeout=1):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=timeout)
            return True
        except OSError:
            return False

    def speak(self, text: str):
        if self.internet_available():
            try:
                self.cloud.speak(text)
                return
            except Exception as e:
                print("⚠️ Cloud TTS failed, using offline TTS")

        self.offline.speak(text)
