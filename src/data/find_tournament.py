import requests
import json

from src.config.config import BASE_URL, HEADERS

query = input("Buscar torneo: ")

url = f"{BASE_URL}/search/all/{query}"

response = requests.get(url, headers=HEADERS)

print("Status:", response.status_code)
print(json.dumps(response.json(), indent=4))