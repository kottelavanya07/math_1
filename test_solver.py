import requests
import json

try:
    print("Testing: solve x^2 + 5x + 6 = 0")
    response = requests.post(
        'http://localhost:5000/solve',
        json={"question": "solve x^2 + 5x + 6 = 0"},
        timeout=5
    )
    print("Status:", response.status_code)
    result = response.json()
    print("Response:")
    print(json.dumps(result, indent=2))
except Exception as e:
    print(f"Error: {e}")
