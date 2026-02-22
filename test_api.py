import requests
import json

url = "http://localhost:5000/solve"
data = {"question": "solve x**2-5*x+6=0"}

try:
    response = requests.post(url, json=data, timeout=5)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
