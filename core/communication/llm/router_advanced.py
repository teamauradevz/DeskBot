import socket
from core.communication.llm.intent_classifier import is_complex_intent
from core.communication.llm.response_validator import is_poor_response

class LLMRouter:
    def __init__(self, cloud_llm, offline_llm):
        self.cloud_llm = cloud_llm
        self.offline_llm = offline_llm

    def _internet_available(self, timeout=1):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=timeout)
            return True
        except OSError:
            return False

    def generate(self, user_text):
        internet = self._internet_available()
        complex_intent = is_complex_intent(user_text)

        # Prefer cloud for complex intent
        if internet and complex_intent:
            response = self.cloud_llm.generate(user_text)

            if not is_poor_response(response, user_text):
                return response

        # Fallbacks
        if internet:
            return self.cloud_llm.generate(user_text)

        return self.offline_llm.generate(user_text)
