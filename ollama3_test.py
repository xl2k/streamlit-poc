import requests
url="http://localhost:11434/api/generate"

payload={
    "model":"llama3:8b",
    "prompt": "what is the most modern city in China?",
    "stream": False
    }
response=requests.post(url, json=payload)
if response.status_code==200:
    result=response.json()
    print("Response:", result.get("response"))
else:
    print("Error:", response.status_code, response.text)

