from llama_cpp import Llama

class OfflineLLM:
    def __init__(self, model_path):
        self.llm = Llama(
            model_path=model_path,
            n_ctx=2048,
            n_threads=4,
            n_batch=128,
            verbose=False
        )

        self.system_prompt = (
            "You are AURA, a helpful, calm, and intelligent desk assistant. "
            "Keep responses concise and clear."
        )

    def generate(self, user_text):
        prompt = f"""
<|system|>
{self.system_prompt}
<|user|>
{user_text}
<|assistant|>
"""

        output = self.llm(
            prompt,
            max_tokens=150,
            temperature=0.6,
            stop=["<|user|>"]
        )

        return output["choices"][0]["text"].strip()
