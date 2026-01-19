#!/usr/bin/env python3
"""
Offline AI Chatbot - Terminal Version
A simple chatbot that uses Ollama to run local LLMs completely offline.
"""

import requests
import json

class OfflineChatbot:
    def __init__(self, model_name="llama3"):
        """Initialize the chatbot with a specific model."""
        self.model_name = model_name
        self.ollama_url = "http://localhost:11434/api/generate"
        
    def send_message(self, message):
        """Send a message to Ollama and get the response."""
        try:
            # Prepare the request payload
            payload = {
                "model": self.model_name,
                "prompt": message,
                "stream": False  # Get complete response at once
            }
            
            # Send POST request to Ollama
            response = requests.post(
                self.ollama_url, 
                json=payload,
                timeout=30
            )
            
            # Check if request was successful
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "No response received")
            else:
                return f"Error: HTTP {response.status_code}"
                
        except requests.exceptions.ConnectionError:
            return "Error: Cannot connect to Ollama. Make sure Ollama is running."
        except requests.exceptions.Timeout:
            return "Error: Request timed out. The model might be processing."
        except Exception as e:
            return f"Error: {str(e)}"
    
    def chat(self):
        """Start the interactive chat session."""
        print(f"🤖 Offline AI Chatbot (Model: {self.model_name})")
        print("Type 'exit' to quit the chat")
        print("-" * 50)
        
        while True:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            # Check if user wants to exit
            if user_input.lower() == "exit":
                print("👋 Goodbye!")
                break
            
            # Skip empty messages
            if not user_input:
                continue
            
            # Send message and get response
            print("🤖 Thinking...")
            response = self.send_message(user_input)
            print(f"Bot: {response}")

def main():
    """Main function to run the chatbot."""
    # You can change the model here (llama3, mistral, etc.)
    chatbot = OfflineChatbot(model_name="mistral")
    
    # Start the chat
    chatbot.chat()

if __name__ == "__main__":
    main()