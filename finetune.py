"""
Fine-tuning utilities for the Swanglish multilingual model.
This module helps prepare datasets and manage fine-tuning jobs on Microsoft Foundry.
"""

import json
import os
from typing import List, Dict
from dotenv import load_dotenv
from azure.ai.ml import MLClient
from azure.identity import DefaultAzureCredential
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FineTuningManager:
    """
    Manager for fine-tuning operations on Microsoft Foundry/Azure ML.
    """
    
    def __init__(self):
        """Initialize the fine-tuning manager."""
        load_dotenv()
        self.ml_client = self._initialize_ml_client()
    
    def _initialize_ml_client(self) -> MLClient:
        """Initialize Azure ML client."""
        subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID")
        resource_group = os.getenv("AZURE_RESOURCE_GROUP")
        workspace_name = os.getenv("AZURE_WORKSPACE_NAME")
        
        if not all([subscription_id, resource_group, workspace_name]):
            raise ValueError(
                "Azure ML configuration incomplete. Please set:\n"
                "AZURE_SUBSCRIPTION_ID, AZURE_RESOURCE_GROUP, AZURE_WORKSPACE_NAME"
            )
        
        credential = DefaultAzureCredential()
        return MLClient(
            credential=credential,
            subscription_id=subscription_id,
            resource_group_name=resource_group,
            workspace_name=workspace_name
        )
    
    def prepare_training_data(
        self,
        conversations: List[Dict],
        output_file: str = "training_data.jsonl"
    ):
        """
        Prepare training data in the format required for fine-tuning.
        
        Args:
            conversations: List of conversation dictionaries
            output_file: Output JSONL file path
            
        Format:
            Each conversation should have:
            {
                "messages": [
                    {"role": "system", "content": "..."},
                    {"role": "user", "content": "..."},
                    {"role": "assistant", "content": "..."}
                ]
            }
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                for conv in conversations:
                    json_line = json.dumps(conv, ensure_ascii=False)
                    f.write(json_line + '\n')
            
            logger.info(f"Training data prepared: {output_file} ({len(conversations)} examples)")
            return output_file
            
        except Exception as e:
            logger.error(f"Error preparing training data: {str(e)}")
            raise
    
    def create_sample_training_data(self) -> List[Dict]:
        """
        Create sample training data for Swahili-English conversations.
        
        Returns:
            List of conversation examples
        """
        system_message = (
            "You are a helpful multilingual assistant that can communicate fluently "
            "in both English and Swahili. You help users communicate effectively in both languages."
        )
        
        examples = [
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "Habari yako?"},
                    {"role": "assistant", "content": "Nzuri sana! Habari yako? Ninaweza kukusaidia vipi leo?"}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "How do you say 'good morning' in Swahili?"},
                    {"role": "assistant", "content": "In Swahili, 'good morning' is 'Habari za asubuhi' or simply 'Habari'. Another common greeting is 'Hujambo' which means 'Hello, how are you?'"}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "Translate 'I love learning new languages' to Swahili"},
                    {"role": "assistant", "content": "The translation is: 'Ninapenda kujifunza lugha mpya'"}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "Unaweza kunisaidia na homework yangu?"},
                    {"role": "assistant", "content": "Ndiyo, naweza kukusaidia! (Yes, I can help you!) What subject is your homework on? Je, homework yako ni ya masomo gani?"}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "What's the difference between 'asante' and 'ahsante'?"},
                    {"role": "assistant", "content": "Both 'asante' and 'ahsante' mean 'thank you' in Swahili. 'Ahsante' is the more common and widely used form, especially in Kenya and Tanzania. 'Asante' is also correct but slightly less formal. Both are perfectly acceptable!"}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": "Nifundishe kuhusu mazingira"},
                    {"role": "assistant", "content": "Mazingira (environment) ni muhimu sana! Let me teach you about the environment:\n\n- Mazingira = Environment\n- Uchafuzi = Pollution\n- Misitu = Forests\n- Maji = Water\n- Hewa = Air\n- Uhifadhi = Conservation\n\nTunahitaji kuhifadhi mazingira yetu! (We need to protect our environment!)"}
                ]
            }
        ]
        
        return examples
    
    def validate_training_data(self, file_path: str) -> bool:
        """
        Validate the format of training data.
        
        Args:
            file_path: Path to JSONL training file
            
        Returns:
            True if valid, False otherwise
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f, 1):
                    data = json.loads(line)
                    
                    if 'messages' not in data:
                        logger.error(f"Line {i}: Missing 'messages' field")
                        return False
                    
                    messages = data['messages']
                    if not isinstance(messages, list) or len(messages) < 2:
                        logger.error(f"Line {i}: Invalid messages format")
                        return False
                    
                    for msg in messages:
                        if 'role' not in msg or 'content' not in msg:
                            logger.error(f"Line {i}: Invalid message format")
                            return False
            
            logger.info(f"Training data validation passed: {file_path}")
            return True
            
        except Exception as e:
            logger.error(f"Validation error: {str(e)}")
            return False


def main():
    """Example usage of the FineTuningManager."""
    print("=" * 60)
    print("Swanglish Fine-Tuning Data Preparation")
    print("=" * 60)
    
    try:
        manager = FineTuningManager()
        
        # Create sample training data
        print("\n1. Creating sample training data...")
        sample_data = manager.create_sample_training_data()
        print(f"   Created {len(sample_data)} sample conversations")
        
        # Prepare training file
        print("\n2. Preparing training file...")
        output_file = "data/training_data.jsonl"
        os.makedirs("data", exist_ok=True)
        manager.prepare_training_data(sample_data, output_file)
        
        # Validate
        print("\n3. Validating training data...")
        is_valid = manager.validate_training_data(output_file)
        
        if is_valid:
            print("\n✓ Training data is ready!")
            print(f"  File: {output_file}")
            print("\nNext steps:")
            print("1. Add more training examples to improve the model")
            print("2. Upload the data to Azure ML")
            print("3. Create a fine-tuning job in Microsoft Foundry")
        else:
            print("\n✗ Training data validation failed")
            
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("\nPlease ensure your Azure credentials are properly configured.")


if __name__ == "__main__":
    main()
