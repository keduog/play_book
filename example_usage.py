"""
Example usage of the Chatbot
Demonstrates various ways to use the chatbot programmatically.
"""

from chatbot import Chatbot


def example_basic_usage():
    """Basic chatbot usage example."""
    print("=== Basic Usage Example ===\n")
    
    # Initialize chatbot
    chatbot = Chatbot()
    
    # Simple conversation
    response1 = chatbot.chat("Hello! What is Python?")
    print(f"User: Hello! What is Python?")
    print(f"Bot: {response1}\n")
    
    # Continue conversation with context
    response2 = chatbot.chat("Can you give me an example?")
    print(f"User: Can you give me an example?")
    print(f"Bot: {response2}\n")


def example_custom_prompt():
    """Example with custom system prompt."""
    print("\n=== Custom System Prompt Example ===\n")
    
    chatbot = Chatbot()
    
    # Chat with custom system prompt
    response = chatbot.chat(
        "Explain machine learning",
        system_prompt="You are a computer science professor explaining complex topics simply."
    )
    print(f"User: Explain machine learning")
    print(f"Bot: {response}\n")


def example_conversation_history():
    """Example showing conversation history management."""
    print("\n=== Conversation History Example ===\n")
    
    chatbot = Chatbot()
    
    # Have a conversation
    chatbot.chat("My name is Alice")
    chatbot.chat("What's my name?")
    
    # View conversation history
    history = chatbot.get_conversation_history()
    print("Conversation History:")
    for msg in history:
        print(f"  {msg['role']}: {msg['content']}")
    
    # Reset and start fresh
    chatbot.reset_conversation()
    chatbot.chat("What's my name?")
    print("\nAfter reset:")
    print("  Bot won't remember your name anymore")


def example_multiple_conversations():
    """Example with multiple independent conversations."""
    print("\n=== Multiple Conversations Example ===\n")
    
    # Create two separate chatbot instances for different topics
    tech_bot = Chatbot()
    tech_bot.chat("Python is great", system_prompt="You are a tech expert.")
    
    cooking_bot = Chatbot()
    cooking_bot.chat("How do I make pasta?", system_prompt="You are a chef.")
    
    print("Tech Bot conversation:")
    print(f"  History: {len(tech_bot.get_conversation_history())} messages")
    
    print("\nCooking Bot conversation:")
    print(f"  History: {len(cooking_bot.get_conversation_history())} messages")


if __name__ == "__main__":
    try:
        example_basic_usage()
        example_custom_prompt()
        example_conversation_history()
        example_multiple_conversations()
        
        print("\n✅ All examples completed!")
        print("\nNote: Make sure you have configured config.json with valid API credentials.")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("Please check your configuration and API settings.")

