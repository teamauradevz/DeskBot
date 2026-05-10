import os
from openai import OpenAI

class CloudLLM:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        self.system_prompt = (
            "You are AURA, a calm, intelligent desk assistant. "
            "Give clear, concise, and helpful answers."
        )

    def generate(self, user_text):
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_text}
            ],
            temperature=0.5,
            max_tokens=200
        )

        return response.choices[0].message.content.strip()
