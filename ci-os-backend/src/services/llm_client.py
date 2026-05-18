import requests

class LocalLLMClient:
    def __init__(self, model_name="llama3", base_url="http://localhost:11434"):
        self.model_name = model_name
        self.base_url = base_url

    def generate(self, prompt: str) -> str:
        """
        Calls the local Ollama API to generate a response offline.
        """
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(f"{self.base_url}/api/generate", json=payload, timeout=30)
            if response.status_code == 200:
                return response.json().get("response", "").strip()
            else:
                print(f"⚠️ Ollama Error: {response.text}")
                return "Error: Local LLM failed to respond."
        except Exception as e:
            print(f"⚠️ LLM Connection Error: Is Ollama running locally? Details: {e}")
            return "Error: Could not connect to Local LLM (Ollama)."

llm_client = LocalLLMClient()
