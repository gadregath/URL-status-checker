import requests

try:
    response = requests.head(input("URL: "), timeout=5)
except requests.exceptions.Timeout:
    print("Timeout expired")
else:
    print(f"Status code: {response.status_code}")
    print(f"Response time: {response.elapsed.total_seconds()} seconds")