import subprocess
import requests
import time
from chatbot import Chat


OLLAMA_URL = "http://127.0.0.1:11434"
MODEL_NAME = "llama3.2"   # Change if you use another model


def start_ollama():
    # Check if Ollama is already running
    try:
        requests.get(OLLAMA_URL)
        print("✅ Ollama is already running.")
        return
    except requests.exceptions.RequestException:
        pass

    print("🚀 Starting Ollama...")

    subprocess.Popen(
        ["ollama", "serve"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    # Wait for Ollama to become available
    for _ in range(30):
        try:
            requests.get(OLLAMA_URL)
            print("✅ Ollama started.")
            return
        except requests.exceptions.RequestException:
            time.sleep(1)

    raise RuntimeError("❌ Failed to start Ollama.")


def check_model():
    try:
        models = subprocess.check_output(
            ["ollama", "list"],
            text=True
        )

        if MODEL_NAME not in models:
            print(f"⬇ Downloading {MODEL_NAME}...")
            subprocess.run(
                ["ollama", "pull", MODEL_NAME],
                check=True
            )

    except Exception as e:
        print("Model check failed:", e)


def main():
    start_ollama()
    check_model()

    print("🤖 Starting ChatBot...\n")

    bot = Chat("examples/Example.template")
    bot.converse("Hi")


if __name__ == "__main__":
    main()