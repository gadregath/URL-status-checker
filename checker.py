import requests

try:
    response = requests.head(input("URL: "), timeout=5)
except requests.exceptions.Timeout:
    print("Timeout expired")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.MissingSchema, requests.exceptions.InvalidSchema, requests.exceptions.InvalidURL:
    print("Invalid URL")
else:
    print(f"Status code: {response.status_code}")
    print(f"Response time: {response.elapsed.total_seconds()} seconds")