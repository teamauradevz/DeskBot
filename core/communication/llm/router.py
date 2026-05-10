import socket

class SimpleLLMRouter:
    def __init__(self, cloud_llm):
        self.cloud_llm = cloud_llm

    def internet_available(self, timeout=1):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=timeout)
            return True
        except OSError:
            return False

    def generate(self, user_text):
        if self.internet_available():
            return self.cloud_llm.generate(user_text)
        else:
            return "Sorry, I’m currently offline."
