import json

class Predictor:
    def __init__(self, llm_client, prompt_template):
        self.llm = llm_client
        self.prompt_template = prompt_template

    def predict(self, news, trend):
        prompt = self.prompt_template.format(
            news=news,
            trend=trend
        )

        response = self.llm.generate(prompt)

        try:
            return json.loads(response)
        except:
            return {
                "error": "Invalid JSON",
                "raw": response
            }