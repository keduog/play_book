"""
Main Chatbot Application
A chatbot that uses LLM (Fanar LLM or other compatible APIs) to generate responses.
"""

import os
from llm_client import LLMClient
from config import Config


class Chatbot:
    """Main chatbot class that handles conversations and LLM integration."""
    
    def __init__(self, config_file=None):
        """Initialize the chatbot with configuration."""
        self.config = Config(config_file)
        self.llm_client = LLMClient(self.config)
        self.conversation_history = []
        
    def chat(self, user_message, system_prompt=None):
        """
        Process a user message and generate a response.
        
        Args:
            user_message (str): The user's input message
            system_prompt (str, optional): Custom system prompt for this conversation
            
        Returns:
            str: The chatbot's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Generate response using LLM
        response = self.llm_client.generate_response(
            messages=self.conversation_history,
            system_prompt=system_prompt or self.config.system_prompt
        )
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        return response
    
    def reset_conversation(self):
        """Reset the conversation history."""
        self.conversation_history = []
    
    def get_conversation_history(self):
        """Get the full conversation history."""
        return self.conversation_history


def main():
    """Main entry point for command-line interaction."""
    print("🤖 Chatbot initialized! Type 'quit' or 'exit' to end the conversation.")
    print("Type 'reset' to clear conversation history.\n")
    
    chatbot = Chatbot()
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
                
            if user_input.lower() == 'reset':
                chatbot.reset_conversation()
                print("🔄 Conversation history cleared!")
                continue
            
            print("\n🤖 Chatbot: ", end="", flush=True)
            response = chatbot.chat(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please check your configuration and API settings.")


if __name__ == "__main__":
    main()

