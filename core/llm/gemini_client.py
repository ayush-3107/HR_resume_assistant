import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


class GeminiClient:

    def __init__(self):

        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.client = genai

    def generate(self, prompt: str):

        model = genai.GenerativeModel(
            model_name="gemini-2.0-flash",
            generation_config=genai.types.GenerationConfig(
                temperature=0.1,
                top_p=0.8,
                top_k=20,
                max_output_tokens=2048,
                response_mime_type="application/json",
            )
        )
        response = model.generate_content(prompt)
        return response.text