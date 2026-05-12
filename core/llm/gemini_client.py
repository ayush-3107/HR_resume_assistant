import os
from dotenv import load_dotenv

load_dotenv()

try:
    # Try new google-genai API first
    import genai
    
    class GeminiClient:
        def __init__(self):
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY not set in environment")
            genai.api_key = api_key

        def generate(self, prompt: str):
            model = genai.GenerativeModel("gemini-2.0-flash")
            response = model.generate_content(prompt)
            return response.text

except (ImportError, AttributeError):
    # Fallback to older google.generativeai API
    import google.generativeai as genai_old
    
    class GeminiClient:
        def __init__(self):
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise ValueError("GEMINI_API_KEY not set in environment")
            genai_old.configure(api_key=api_key)

        def generate(self, prompt: str):
            model = genai_old.GenerativeModel(
                model_name="gemini-2.0-flash",
                generation_config=genai_old.types.GenerationConfig(
                    temperature=0.1,
                    top_p=0.8,
                    top_k=20,
                    max_output_tokens=2048,
                    response_mime_type="application/json",
                )
            )
            response = model.generate_content(prompt)
            return response.text