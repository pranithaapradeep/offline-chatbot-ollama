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

🚀 **Use Cases**:

Offline AI assistant for students
AI chatbot for learning & experimentation
Private conversational AI (no data leakage)
College mini project / internship submission
Demo project for understanding LLMs

🎯 **Project Objectives**:

To understand how Large Language Models work locally
To build an AI chatbot without cloud dependency
To explore REST-based communication with LLMs
To create a beginner-friendly AI project using Python

🧠 **Learning Outcomes**:

By working on this project, you will learn:
How to run LLMs locally using Ollama
How Python interacts with REST APIs
Basics of prompt-based AI interaction
How to build AI projects without paid APIs
Structuring real-world AI applications

🔐 **Privacy & Security**:

All data is processed locally on the user’s machine
No messages are sent to external servers
No API keys or authentication required
Ensures complete data privacy
