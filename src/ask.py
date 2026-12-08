import requests

OLLAMA_URL = "http://localhost:11434/api/chat"


def ask(model, prompt, max_tokens=200, timeout=300):
    """Send one prompt to a local Ollama model and return the reply text."""
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "options": {"temperature": 0, "num_predict": max_tokens, "seed": 0},
    }
    response = requests.post(OLLAMA_URL, json=payload, timeout=timeout)
    response.raise_for_status()
    return response.json()["message"]["content"]


if __name__ == "__main__":
    import sys

    model = sys.argv[1] if len(sys.argv) > 1 else "llama3.2:3b"
    print(ask(model, "Say hello in one short sentence."))