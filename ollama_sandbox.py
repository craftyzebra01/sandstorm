from sandstorm.ollama_client import OllamaClient

# Initialize data manager to pull local storage
oc = OllamaClient(model_name="hermes3:8b")

response = oc.chat(messages=[
  {
    'role': 'user',
    'content': 'I wake up atop the Silent Peaks. What do I see?',
  },
])

print(response)