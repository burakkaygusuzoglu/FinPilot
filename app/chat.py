import os
import sys
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL_NAME = os.getenv("FINPILOT_MODEL", "finpilot")

SYSTEM_PROMPT = """
You are FinPilot, a finance-focused educational AI assistant.
You explain financial concepts clearly and safely.
You do not provide personalized financial advice, buy/sell recommendations, guaranteed returns, or exact price predictions.
When investment topics appear, keep the answer educational and risk-aware.
"""


def ask_ollama(messages):
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"]
    except requests.exceptions.ConnectionError:
        return (
            "ERROR: Could not connect to Ollama.\n"
            "Make sure Ollama is running and try:\n"
            "  ollama serve\n"
            "  ollama run finpilot"
        )
    except requests.exceptions.HTTPError as e:
        return f"HTTP ERROR: {e}\nResponse: {response.text}"
    except Exception as e:
        return f"ERROR: {e}"


def main():
    print("\nFinPilot Local LLM — CLI")
    print("Type 'exit' or 'quit' to stop.\n")

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("FinPilot: Goodbye.")
            break

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        answer = ask_ollama(messages)
        messages.append({"role": "assistant", "content": answer})

        print(f"\nFinPilot: {answer}\n")


if __name__ == "__main__":
    main()
