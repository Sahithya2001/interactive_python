import requests

def ask_ai(question):

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "gemma4:e4b",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data)

    response.raise_for_status()

    result = response.json()

    return result["response"]


question = input("Ask something: ")

answer = ask_ai(question)

print("AI Response:", answer)