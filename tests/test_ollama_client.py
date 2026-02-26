import unittest
from unittest.mock import MagicMock, patch
from sandstorm.ollama_client import OllamaClient

class TestOllamaClient(unittest.TestCase):
    @patch('sandstorm.ollama_client.Client')
    def test_init(self, mock_client_class):
        # Test default port addition
        client = OllamaClient("127.0.0.1", "test-model")
        mock_client_class.assert_called_with(host="http://127.0.0.1:11434")
        self.assertEqual(client.model_name, "test-model")

        # Test with port
        client_with_port = OllamaClient("127.0.0.1:8080", "test-model")
        mock_client_class.assert_called_with(host="http://127.0.0.1:8080")

        # Test with http scheme
        client_with_scheme = OllamaClient("https://remote-ollama:11434", "test-model")
        mock_client_class.assert_called_with(host="https://remote-ollama:11434")

    @patch('sandstorm.ollama_client.Client')
    def test_chat(self, mock_client_class):
        mock_instance = MagicMock()
        mock_client_class.return_value = mock_instance
        
        # Mocking the response structure of ollama client
        mock_instance.chat.return_value = {
            'message': {
                'content': 'Hello from mocked Ollama!'
            }
        }
        
        client = OllamaClient("127.0.0.1", "test-model")
        response = client.chat("Hi there")
        
        mock_instance.chat.assert_called_with(
            model="test-model",
            messages=[{'role': 'user', 'content': "Hi there"}]
        )
        self.assertEqual(response, 'Hello from mocked Ollama!')

if __name__ == '__main__':
    unittest.main()
