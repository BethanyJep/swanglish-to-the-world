"""
Example usage scripts for the Swanglish Agent.
"""

from agent import SwanglishAgent


def example_basic_conversation():
    """Example: Basic conversation in Swahili and English."""
    print("\n" + "=" * 60)
    print("Example 1: Basic Bilingual Conversation")
    print("=" * 60)
    
    agent = SwanglishAgent()
    
    # Swahili greeting
    response = agent.chat("Habari yako?")
    print(f"User: Habari yako?")
    print(f"Agent: {response}\n")
    
    # English response
    response = agent.chat("I'm doing well, thank you!")
    print(f"User: I'm doing well, thank you!")
    print(f"Agent: {response}\n")
    
    # Mixed language
    response = agent.chat("Unaweza kunisaidia na homework yangu?")
    print(f"User: Unaweza kunisaidia na homework yangu?")
    print(f"Agent: {response}\n")


def example_translation():
    """Example: Translation between languages."""
    print("\n" + "=" * 60)
    print("Example 2: Translation")
    print("=" * 60)
    
    agent = SwanglishAgent()
    
    # English to Swahili
    response = agent.chat("How do you say 'I love learning' in Swahili?")
    print(f"User: How do you say 'I love learning' in Swahili?")
    print(f"Agent: {response}\n")
    
    # Swahili to English
    response = agent.chat("Translate 'Ninapenda kusoma vitabu' to English")
    print(f"User: Translate 'Ninapenda kusoma vitabu' to English")
    print(f"Agent: {response}\n")


def example_cultural_context():
    """Example: Learning with cultural context."""
    print("\n" + "=" * 60)
    print("Example 3: Cultural Context")
    print("=" * 60)
    
    agent = SwanglishAgent()
    
    response = agent.chat("Tell me about common Swahili greetings and when to use them")
    print(f"User: Tell me about common Swahili greetings and when to use them")
    print(f"Agent: {response}\n")


def example_conversation_memory():
    """Example: Conversation with memory."""
    print("\n" + "=" * 60)
    print("Example 4: Conversation Memory")
    print("=" * 60)
    
    agent = SwanglishAgent()
    
    # First message
    response = agent.chat("I'm planning to visit Kenya next month")
    print(f"User: I'm planning to visit Kenya next month")
    print(f"Agent: {response}\n")
    
    # Follow-up that requires context
    response = agent.chat("What Swahili phrases should I learn before going?")
    print(f"User: What Swahili phrases should I learn before going?")
    print(f"Agent: {response}\n")
    
    # Another follow-up
    response = agent.chat("Asante! Can you teach me how to ask for directions?")
    print(f"User: Asante! Can you teach me how to ask for directions?")
    print(f"Agent: {response}\n")


def example_programmatic_usage():
    """Example: Using the agent programmatically."""
    print("\n" + "=" * 60)
    print("Example 5: Programmatic Usage")
    print("=" * 60)
    
    # Initialize agent
    agent = SwanglishAgent()
    
    # List of phrases to translate
    phrases = [
        "Good morning",
        "How are you?",
        "Thank you very much",
        "Where is the bathroom?",
        "I need help"
    ]
    
    print("Translating common phrases to Swahili:\n")
    for phrase in phrases:
        response = agent.chat(f"Translate '{phrase}' to Swahili")
        print(f"English: {phrase}")
        print(f"Translation: {response}\n")
    
    # Clear history for clean state
    agent.clear_history()
    print("Conversation history cleared")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("Swanglish Agent - Usage Examples")
    print("=" * 60)
    
    try:
        # Run examples
        example_basic_conversation()
        example_translation()
        example_cultural_context()
        example_conversation_memory()
        example_programmatic_usage()
        
        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError running examples: {str(e)}")
        print("\nPlease ensure:")
        print("1. You have configured your .env file")
        print("2. Azure credentials are valid")
        print("3. All dependencies are installed")


if __name__ == "__main__":
    main()
