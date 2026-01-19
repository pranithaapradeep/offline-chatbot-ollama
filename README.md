# Offline AI Chatbot with Ollama

A beginner-friendly offline AI chatbot that runs completely locally using Ollama and Python.

## Project Structure
```
offline-ai-chatbot/
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── chatbot_terminal.py    # Terminal-based chatbot
├── chatbot_streamlit.py   # Web UI version (optional)
└── setup_instructions.md  # Detailed setup guide
```

## Quick Start

### 1. Install Ollama
Download and install Ollama from: https://ollama.ai/

### 2. Pull a Model
```bash
# Choose one of these models:
ollama pull llama3        # Recommended for most users
ollama pull mistral       # Lighter alternative
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Chatbot

**Terminal Version:**
```bash
python chatbot_terminal.py
```

**Web UI Version (Optional):**
```bash
streamlit run chatbot_streamlit.py
```

## How It Works

The chatbot communicates with Ollama through its REST API:
1. User types a message
2. Python sends HTTP POST request to Ollama (localhost:11434)
3. Ollama processes the message using the local LLM
4. Response is returned and displayed to user
5. Chat continues until user types "exit"

## Features

- ✅ Completely offline (no internet required after setup)
- ✅ No OpenAI or external APIs
- ✅ Simple terminal interface
- ✅ Optional web UI with Streamlit
- ✅ Easy to understand code with comments
- ✅ Beginner-friendly setup

## Troubleshooting

If you get connection errors:
1. Make sure Ollama is running: `ollama serve`
2. Check if model is installed: `ollama list`
3. Verify Ollama is accessible: `curl http://localhost:11434/api/tags`