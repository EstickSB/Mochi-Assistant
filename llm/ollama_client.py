import requests
import json
from core.config import OLLAMA_HOST, MODEL_NAME

class OllamaClient:
    def __init__(self, host=OLLAMA_HOST, model=MODEL_NAME):
        self.host = host
        self.model = model
        self.chat_url = f"{self.host}/api/chat"

    def chat(self, messages):
        """Send chat messages to Ollama and get response"""
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        try:
            response = requests.post(self.chat_url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data["message"]["content"]
        except requests.exceptions.ConnectionError:
            return '[{"action": "speak", "params": {"text": "Error: Could not connect to Ollama. Make sure it is running locally."}}]'
        except Exception as e:
            return f'[{{"action": "speak", "params": {{"text": "Error communicating with Ollama: {e}"}}}}]'
