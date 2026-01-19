#!/usr/bin/env python3
"""
Offline AI Chatbot - Streamlit Web UI Version
A web interface for the offline chatbot using Streamlit.
"""

import streamlit as st
import requests
import json

class StreamlitChatbot:
    def __init__(self, model_name="llama3"):
        """Initialize the chatbot with a specific model."""
        self.model_name = model_name
        self.ollama_url = "http://localhost:11434/api/generate"
    
    def send_message(self, message):
        """Send a message to Ollama and get the response."""
        try:
            payload = {
                "model": self.model_name,
                "prompt": message,
                "stream": False
            }
            
            response = requests.post(
                self.ollama_url, 
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "No response received")
            else:
                return f"Error: HTTP {response.status_code}"
                
        except requests.exceptions.ConnectionError:
            return "❌ Cannot connect to Ollama. Make sure Ollama is running."
        except requests.exceptions.Timeout:
            return "⏱️ Request timed out. The model might be processing."
        except Exception as e:
            return f"❌ Error: {str(e)}"

def main():
    """Main Streamlit app."""
    st.set_page_config(
        page_title="Offline AI Chatbot",
        page_icon="🤖",
        layout="centered"
    )
    
    st.title("🤖 Offline AI Chatbot")
    st.caption("Powered by Ollama - Completely Offline")
    
    # Model selection
    model = st.selectbox(
        "Choose Model:",
        ["llama3", "mistral", "codellama"],
        index=0
    )
    
    # Initialize chatbot
    if "chatbot" not in st.session_state:
        st.session_state.chatbot = StreamlitChatbot(model)
    
    # Update model if changed
    if st.session_state.chatbot.model_name != model:
        st.session_state.chatbot = StreamlitChatbot(model)
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.chatbot.send_message(prompt)
            st.markdown(response)
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Clear chat button
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if __name__ == "__main__":
    main()