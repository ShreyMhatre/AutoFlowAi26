import requests
import json

url = "http://localhost:8000/agent/stream"
payload = {
    "message": "Send an email to shreymhatre9@gmail.com wishing him good evening at 5:50pm",
    "thread_id": "test_123",
    "username": "admin"
}
headers = {"Content-Type": "application/json"}

try:
    response = requests.post(url, json=payload, stream=True)
    for line in response.iter_lines():
        if line:
            print(line.decode('utf-8'))
except Exception as e:
    print(f"Error: {e}")
