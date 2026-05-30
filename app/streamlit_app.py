import os
import requests
import streamlit as st

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
DEFAULT_MODEL = os.getenv("FINPILOT_MODEL", "finpilot")

SYSTEM_PROMPT = """
You are FinPilot, a finance-focused educational AI assistant.

Your role:
- Explain financial concepts clearly.
- Help with financial ratios, statements, risk factors, valuation basics, and macroeconomic terms.
- Use beginner-friendly explanations when needed.
- Keep answers practical and structured.

Safety:
- Do not provide personalized financial advice.
- Do not give buy/sell/hold recommendations.
- Do not guarantee returns.
- Do not predict exact future prices.
- If the user asks for investment advice, provide an educational framework instead.

Always be clear when something is uncertain.
"""


st.set_page_config(
    page_title="FinPilot Local LLM",
    page_icon="📊",
    layout="centered",
)

st.title("📊 FinPilot Local LLM")
st.caption("A local finance-focused AI assistant powered by Ollama.")

with st.sidebar:
    st.header("Settings")
    model_name = st.text_input("Ollama model", value=DEFAULT_MODEL)
    st.markdown(
        """
        **Recommended setup**
        ```bash
        ollama pull qwen2.5:7b
        ollama create finpilot -f ollama/Modelfile
        ollama run finpilot
        ```
        """
    )
    st.warning(
        "Educational use only. This app does not provide financial advice.",
        icon="⚠️",
    )

    if st.button("Clear chat"):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()


def initialize_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]


def ask_ollama(model, messages):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=180)
    response.raise_for_status()
    data = response.json()
    return data["message"]["content"]


initialize_chat()

for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input("Ask a finance question...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("FinPilot is thinking..."):
            try:
                answer = ask_ollama(model_name, st.session_state.messages)
            except requests.exceptions.ConnectionError:
                answer = (
                    "I could not connect to Ollama. Make sure it is running:\n\n"
                    "```bash\nollama serve\nollama run finpilot\n```"
                )
            except requests.exceptions.HTTPError as e:
                answer = (
                    f"Ollama returned an HTTP error:\n\n`{e}`\n\n"
                    "Check whether the model name exists with:\n\n"
                    "```bash\nollama list\n```"
                )
            except Exception as e:
                answer = f"Unexpected error: `{e}`"

            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
