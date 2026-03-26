import requests
import json
import sys
import os

# Add the project root to the Python path to allow importing from the 'core' module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.config import GROQ_API_KEY, MODEL_NAME

class GroqClient:
    def __init__(self, api_key=GROQ_API_KEY, model=MODEL_NAME):
        self.api_key = api_key
        self.model = model
        self.chat_url = "https://api.groq.com/openai/v1/chat/completions"

    def chat(self, messages):
        """Send chat messages to Groq and get response"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.1
        }
        
        try:
            response = requests.post(self.chat_url, headers=headers, json=payload)
            if not response.ok:
                error_msg = response.text.replace('"', '\\"')
                return f'[{{"action": "respond", "params": {{"message": "Groq API Error: {error_msg}"}}}}]'
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            return f'[{{"action": "respond", "params": {{"message": "Error communicating with Groq: {e}"}}}}]'
