"""
Swanglish Multilingual Agent
A conversational AI agent using Microsoft Foundry for Swahili-English communication
"""

import os
import logging
from typing import List, Dict, Optional
from dotenv import load_dotenv
from openai import AzureOpenAI
import yaml

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SwanglishAgent:
    """
    A multilingual conversational agent that supports both Swahili and English.
    Built on Azure OpenAI through Microsoft Foundry.
    """
    
    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize the Swanglish Agent.
        
        Args:
            config_path: Path to the configuration file
        """
        load_dotenv()
        self.config = self._load_config(config_path)
        self.client = self._initialize_client()
        self.conversation_history: List[Dict[str, str]] = []
        
        # System prompt from config
        self.system_prompt = self.config.get('system_prompt', 
            "You are a helpful multilingual assistant.")
        
        logger.info("Swanglish Agent initialized successfully")
    
    def _load_config(self, config_path: str) -> dict:
        """Load configuration from YAML file."""
        try:
            with open(config_path, 'r') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            logger.warning(f"Config file {config_path} not found, using defaults")
            return {}
    
    def _initialize_client(self) -> AzureOpenAI:
        """Initialize Azure OpenAI client for Microsoft Foundry."""
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
        
        if not api_key or not endpoint:
            raise ValueError(
                "Azure OpenAI credentials not found. "
                "Please set AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT"
            )
        
        return AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=endpoint
        )
    
    def _build_messages(self, user_message: str) -> List[Dict[str, str]]:
        """Build the message list for the API call."""
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # Add conversation history
        max_history = self.config.get('conversation', {}).get('max_history', 10)
        messages.extend(self.conversation_history[-max_history:])
        
        # Add current message
        messages.append({"role": "user", "content": user_message})
        
        return messages
    
    def chat(self, message: str) -> str:
        """
        Send a message to the agent and get a response.
        
        Args:
            message: User's message in English, Swahili, or mixed
            
        Returns:
            Agent's response
        """
        try:
            messages = self._build_messages(message)
            
            # Get model parameters from config
            model_config = self.config.get('model', {})
            deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", 
                                       model_config.get('deployment', 'gpt-4'))
            
            response = self.client.chat.completions.create(
                model=deployment_name,
                messages=messages,
                temperature=model_config.get('temperature', 0.7),
                max_tokens=model_config.get('max_tokens', 800),
                top_p=model_config.get('top_p', 0.95),
                frequency_penalty=model_config.get('frequency_penalty', 0),
                presence_penalty=model_config.get('presence_penalty', 0)
            )
            
            assistant_message = response.choices[0].message.content
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": message})
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except Exception as e:
            logger.error(f"Error in chat: {str(e)}")
            raise
    
    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        logger.info("Conversation history cleared")
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the current conversation history."""
        return self.conversation_history.copy()


def main():
    """Example usage of the Swanglish Agent."""
    try:
        agent = SwanglishAgent()
        
        print("=" * 60)
        print("Swanglish Multilingual Agent")
        print("Communicate freely in English and Swahili!")
        print("=" * 60)
        print("\nCommands:")
        print("  - Type your message in English or Swahili")
        print("  - Type 'clear' to clear conversation history")
        print("  - Type 'quit' or 'exit' to end the session")
        print("=" * 60)
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nKwaheri! Goodbye!")
                break
            
            if user_input.lower() == 'clear':
                agent.clear_history()
                print("\n[Conversation history cleared]")
                continue
            
            try:
                response = agent.chat(user_input)
                print(f"\nAgent: {response}")
            except Exception as e:
                print(f"\nError: {str(e)}")
                print("Please check your configuration and try again.")
                
    except Exception as e:
        print(f"Failed to initialize agent: {str(e)}")
        print("\nPlease ensure:")
        print("1. You have created a .env file from .env.example")
        print("2. All Azure credentials are properly configured")
        print("3. Your Microsoft Foundry workspace is set up")


if __name__ == "__main__":
    main()
