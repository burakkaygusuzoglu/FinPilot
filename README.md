# FinPilot Local LLM

**FinPilot** is a local finance-focused AI assistant that runs on your own computer using Ollama and Streamlit.

This is **V1** of the project:
- Local LLM assistant
- Finance-focused system prompt
- Streamlit chat interface
- CLI chat interface
- Ollama Modelfile
- GitHub-ready project structure

> Educational use only. This project does not provide financial advice, investment recommendations, buy/sell signals, or price predictions.

---

## Project Goal

FinPilot explains financial concepts clearly and safely.

Example tasks:

- Explain P/E ratio
- Explain balance sheet items
- Summarize financial risk factors
- Compare debt-to-equity and current ratio
- Explain cash flow statements
- Teach beginner-friendly finance concepts

FinPilot should **not** answer questions like:

- "Should I buy this stock?"
- "Which coin will 10x?"
- "Give me a guaranteed investment strategy."

---

## Tech Stack

- **Local LLM Runtime:** Ollama
- **Base Model:** Qwen 2.5 7B by default
- **UI:** Streamlit
- **Language:** Python
- **Future V2:** QLoRA fine-tuning
- **Future V3:** RAG over financial reports and PDFs

---

## Folder Structure

```text
FinPilot-Local-LLM/
│
├── app/
│   ├── chat.py
│   └── streamlit_app.py
│
├── ollama/
│   └── Modelfile
│
├── examples/
│   └── sample_prompts.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── training/
│   └── README.md
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

## 1. Install Ollama

Download and install Ollama:

https://ollama.com/download

Then check:

```bash
ollama --version
```

---

## 2. Pull the Base Model

Recommended for a 12 GB VRAM GPU:

```bash
ollama pull qwen2.5:7b
```

Alternative lighter model:

```bash
ollama pull phi3.5
```

---

## 3. Create the FinPilot Model

From the project root:

```bash
ollama create finpilot -f ollama/Modelfile
```

Run it:

```bash
ollama run finpilot
```

---

## 4. Create Python Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Windows CMD:

```bash
.venv\Scripts\activate.bat
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 5. Run Streamlit App

```bash
streamlit run app/streamlit_app.py
```

Default local address:

```text
http://localhost:8501
```

---

## 6. Run CLI Chat

```bash
python app/chat.py
```

---

## Example Questions

```text
Explain P/E ratio like I am a beginner.
```

```text
What does a high debt-to-equity ratio usually indicate?
```

```text
Explain the difference between revenue, gross profit, operating profit, and net income.
```

```text
Analyze this company from a risk perspective:
Revenue is growing, but free cash flow is negative and debt is increasing.
```

---

## Roadmap

### V1 — Local Finance Assistant

- [x] Ollama local model
- [x] Finance-focused system prompt
- [x] Streamlit UI
- [x] CLI app
- [x] GitHub-ready README

### V2 — QLoRA Fine-Tuning

- [ ] Finance instruction dataset
- [ ] Data cleaning pipeline
- [ ] QLoRA training script
- [ ] LoRA adapter export
- [ ] Evaluation prompts

### V3 — Financial RAG Assistant

- [ ] Upload financial reports
- [ ] PDF parsing
- [ ] Vector database
- [ ] Source-grounded answers
- [ ] Risk analysis report generator

---

## Disclaimer

This project is for educational and research purposes only.  
It does not provide financial advice, investment recommendations, buy/sell signals, or guaranteed predictions.  
Always consult a qualified financial professional before making investment decisions.

---

## Author

Burak Kaygusuzoğlu
