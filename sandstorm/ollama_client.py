from ollama import Client

class OllamaClient:
    def __init__(self, ip: str = "http://localhost:11434", model_name: str = "ministral-3"):
        """
        Initialize the Ollama client.
        
        Args:
            ip: The IP address (and optionally port) of the Ollama server.
            model_name: The name of the model to use.
        """
        # Ensure the host has a scheme and default port if not provided
        if not ip.startswith("http"):
            host = f"http://{ip}"
        else:
            host = ip
            
        if ":" not in host.replace("://", ""):
            host = f"{host}:11434"
            
        self.client = Client(host=host)
        self.model_name = model_name

    def chat(self, messages: list[dict[str, str]], stream=True) -> str:
        """
        Send a conversation history to Ollama and return the response.
        
        Args:
            messages: A list of message dictionaries (e.g., [{'role': 'user', 'content': 'hi'}])
            
        Returns:
            The content of the AI response message.
        """
        response = self.client.chat(
            model=self.model_name,
            messages=messages,
            stream=stream
        )

        # return response['message']['content']
        # return response
        for chunk in response:
            yield chunk["message"]["content"]
        
