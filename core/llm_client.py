import os
from openai import OpenAI

class LLMClient:
    def __init__(self, config):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = config["model_name"]
        self.max_tokens = config["max_tokens"]
        self.temperature = config["temperature"]

    def generate(self, prompt):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=self.max_tokens,
            temperature=self.temperature,
        )
        return response.choices[0].message.content