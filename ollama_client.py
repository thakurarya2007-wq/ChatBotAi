
import subprocess
import time
import requests

class OllamaClient:
    def __init__(self, model="llama3.2", host="http://127.0.0.1:11434"):
        self.model = model
        self.host = host
        self.generate_url = f"{host}/api/generate"

    def start(self):
        try:
            requests.get(self.host, timeout=2)
            return
        except requests.RequestException:
            pass

        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        for _ in range(30):
            try:
                requests.get(self.host, timeout=2)
                break
            except requests.RequestException:
                time.sleep(1)
        else:
            raise RuntimeError("Could not start Ollama.")

        self.ensure_model()

    def ensure_model(self):
        try:
            models = subprocess.check_output(["ollama", "list"], text=True)
            if self.model not in models:
                subprocess.run(["ollama", "pull", self.model], check=True)
        except Exception as e:
            raise RuntimeError(f"Model check failed: {e}")

    def chat(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        r = requests.post(self.generate_url, json=payload, timeout=180)
        r.raise_for_status()
        return r.json().get("response", "").strip()
