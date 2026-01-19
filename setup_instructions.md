# Setup Instructions - Offline AI Chatbot

## Step 1: Install Ollama

### Windows:
1. Go to https://ollama.ai/
2. Click "Download for Windows"
3. Run the installer and follow the setup wizard
4. Ollama will start automatically after installation

### macOS:
```bash
# Using Homebrew (recommended)
brew install ollama

# Or download from https://ollama.ai/
```

### Linux:
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

## Step 2: Start Ollama Service

Open a terminal/command prompt and run:
```bash
ollama serve
```

Keep this terminal open - Ollama needs to run in the background.

## Step 3: Download a Model

Open a **new** terminal/command prompt and run:

```bash
# For most users (recommended):
ollama pull llama3

# For lighter/faster option:
ollama pull mistral

# For coding assistance:
ollama pull codellama
```

**Note:** First download will take time (2-4GB models).

## Step 4: Verify Installation

Check if everything works:
```bash
# List installed models
ollama list

# Test the model
ollama run llama3
```

Type a test message, then type `/bye` to exit.

## Step 5: Setup Python Environment

### Install Python (if not installed):
- Download from https://python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

### Install Dependencies:
```bash
# Navigate to project folder
cd "c:\Users\prani\OneDrive\Desktop\Documents\projects\offline ai chatbot"

# Install required packages
pip install -r requirements.txt
```

## Step 6: Run the Chatbot

### Terminal Version:
```bash
python chatbot_terminal.py
```

### Web UI Version:
```bash
streamlit run chatbot_streamlit.py
```

The web version will open in your browser at http://localhost:8501

## Troubleshooting

### "Cannot connect to Ollama" Error:
1. Make sure Ollama is running: `ollama serve`
2. Check if the service is accessible:
   ```bash
   curl http://localhost:11434/api/tags
   ```

### "Model not found" Error:
1. Check installed models: `ollama list`
2. Pull the model: `ollama pull llama3`

### Python Import Errors:
1. Make sure you're in the right directory
2. Reinstall dependencies: `pip install -r requirements.txt`

### Port Already in Use (Streamlit):
```bash
streamlit run chatbot_streamlit.py --server.port 8502
```

## How the Communication Works

```
User Input → Python Script → HTTP Request → Ollama → Local LLM → Response → Display
```

1. **User types message** in terminal or web interface
2. **Python script** receives the input
3. **HTTP POST request** sent to `http://localhost:11434/api/generate`
4. **Ollama** processes the request using the local model
5. **LLM generates response** completely offline
6. **Response returned** via HTTP and displayed to user

No internet connection needed after initial setup!