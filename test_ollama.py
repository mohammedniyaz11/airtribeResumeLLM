import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.2:latest",
        "prompt": "Say Hello",
        "stream": False
    }
)

print(response.json()["response"])