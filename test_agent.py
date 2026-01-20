"""
Simple tests to validate the Swanglish Agent implementation.
Note: These tests require Azure credentials to run fully.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent import SwanglishAgent


class TestSwanglishAgentStructure(unittest.TestCase):
    """Test the structure and initialization of the agent."""
    
    def test_agent_imports(self):
        """Test that the agent module can be imported."""
        try:
            from agent import SwanglishAgent
            self.assertTrue(True)
        except ImportError as e:
            self.fail(f"Failed to import SwanglishAgent: {e}")
    
    def test_config_exists(self):
        """Test that config.yaml exists."""
        config_path = os.path.join(os.path.dirname(__file__), "config.yaml")
        self.assertTrue(os.path.exists(config_path), "config.yaml should exist")
    
    def test_requirements_exists(self):
        """Test that requirements.txt exists."""
        req_path = os.path.join(os.path.dirname(__file__), "requirements.txt")
        self.assertTrue(os.path.exists(req_path), "requirements.txt should exist")
    
    def test_env_example_exists(self):
        """Test that .env.example exists."""
        env_path = os.path.join(os.path.dirname(__file__), ".env.example")
        self.assertTrue(os.path.exists(env_path), ".env.example should exist")


class TestSwanglishAgentMocked(unittest.TestCase):
    """Test agent functionality with mocked Azure services."""
    
    @patch.dict(os.environ, {
        'AZURE_OPENAI_API_KEY': 'test_key',
        'AZURE_OPENAI_ENDPOINT': 'https://test.openai.azure.com/',
        'AZURE_OPENAI_DEPLOYMENT_NAME': 'test_deployment'
    })
    @patch('agent.AzureOpenAI')
    def test_agent_initialization(self, mock_azure_client):
        """Test agent initializes with mocked credentials."""
        mock_client_instance = Mock()
        mock_azure_client.return_value = mock_client_instance
        
        agent = SwanglishAgent()
        
        self.assertIsNotNone(agent)
        self.assertEqual(agent.conversation_history, [])
        self.assertTrue(hasattr(agent, 'client'))
        self.assertTrue(hasattr(agent, 'system_prompt'))
    
    @patch.dict(os.environ, {
        'AZURE_OPENAI_API_KEY': 'test_key',
        'AZURE_OPENAI_ENDPOINT': 'https://test.openai.azure.com/',
        'AZURE_OPENAI_DEPLOYMENT_NAME': 'test_deployment'
    })
    @patch('agent.AzureOpenAI')
    def test_conversation_history_management(self, mock_azure_client):
        """Test conversation history is managed correctly."""
        mock_client_instance = Mock()
        mock_azure_client.return_value = mock_client_instance
        
        # Mock the response
        mock_response = Mock()
        mock_response.choices = [Mock()]
        mock_response.choices[0].message.content = "Nzuri sana!"
        mock_client_instance.chat.completions.create.return_value = mock_response
        
        agent = SwanglishAgent()
        
        # Send a message
        agent.chat("Habari yako?")
        
        # Check history
        history = agent.get_conversation_history()
        self.assertEqual(len(history), 2)  # User message + assistant response
        self.assertEqual(history[0]['role'], 'user')
        self.assertEqual(history[0]['content'], 'Habari yako?')
        self.assertEqual(history[1]['role'], 'assistant')
    
    @patch.dict(os.environ, {
        'AZURE_OPENAI_API_KEY': 'test_key',
        'AZURE_OPENAI_ENDPOINT': 'https://test.openai.azure.com/',
        'AZURE_OPENAI_DEPLOYMENT_NAME': 'test_deployment'
    })
    @patch('agent.AzureOpenAI')
    def test_clear_history(self, mock_azure_client):
        """Test clearing conversation history."""
        mock_client_instance = Mock()
        mock_azure_client.return_value = mock_client_instance
        
        agent = SwanglishAgent()
        agent.conversation_history = [
            {"role": "user", "content": "test"},
            {"role": "assistant", "content": "response"}
        ]
        
        agent.clear_history()
        self.assertEqual(len(agent.conversation_history), 0)


class TestFineTuningModule(unittest.TestCase):
    """Test fine-tuning utilities."""
    
    def test_finetune_imports(self):
        """Test that finetune module can be imported."""
        try:
            from finetune import FineTuningManager
            self.assertTrue(True)
        except ImportError as e:
            self.fail(f"Failed to import FineTuningManager: {e}")
    
    def test_sample_data_generation(self):
        """Test sample training data generation."""
        from finetune import FineTuningManager
        
        with patch.dict(os.environ, {
            'AZURE_SUBSCRIPTION_ID': 'test',
            'AZURE_RESOURCE_GROUP': 'test',
            'AZURE_WORKSPACE_NAME': 'test'
        }):
            with patch('finetune.MLClient'):
                manager = FineTuningManager()
                sample_data = manager.create_sample_training_data()
                
                self.assertIsInstance(sample_data, list)
                self.assertGreater(len(sample_data), 0)
                
                # Check format
                for item in sample_data:
                    self.assertIn('messages', item)
                    self.assertIsInstance(item['messages'], list)
                    
                    for msg in item['messages']:
                        self.assertIn('role', msg)
                        self.assertIn('content', msg)


class TestAPIModule(unittest.TestCase):
    """Test API module structure."""
    
    def test_api_imports(self):
        """Test that API module can be imported."""
        try:
            from api import app
            self.assertTrue(True)
        except ImportError as e:
            self.fail(f"Failed to import API module: {e}")


def run_tests():
    """Run all tests and return results."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestSwanglishAgentStructure))
    suite.addTests(loader.loadTestsFromTestCase(TestSwanglishAgentMocked))
    suite.addTests(loader.loadTestsFromTestCase(TestFineTuningModule))
    suite.addTests(loader.loadTestsFromTestCase(TestAPIModule))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
