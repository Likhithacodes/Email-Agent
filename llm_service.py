import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class LLMService:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            print("Warning: GOOGLE_API_KEY not found in .env")
        else:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.0-flash')

    def get_response(self, user_input):
        if not self.api_key:
            return {"type": "error", "content": "API Key missing. Please set GOOGLE_API_KEY in .env"}

        system_prompt = """
        You are a helpful email assistant.
        Your goal is to help the user send emails or answer general questions.
        
        If the user's input is a request to send an email, you MUST return a JSON object with the following structure:
        {
            "type": "email_intent",
            "to": "email_address_here",
            "subject": "subject_here",
            "body": "body_content_here"
        }
        
        If the user's input is NOT a request to send an email (e.g., "hi", "how are you", "what is the weather"), return a JSON object with:
        {
            "type": "chat",
            "content": "your_response_here"
        }
        
        Do not output markdown code blocks. Output ONLY the raw JSON.
        """

        
        try:
            response = self.model.generate_content(f"{system_prompt}\n\nUser Input: {user_input}")
            text = response.text.strip()
            # Clean up potential markdown code blocks if the model ignores the instruction
            if text.startswith("```json"):
                text = text[7:]
            if text.endswith("```"):
                text = text[:-3]
            return json.loads(text)
        except Exception as e:
            return {"type": "error", "content": f"LLM Error: {str(e)}"}
