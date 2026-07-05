import requests

from src.config.config import HEADERS, BASE_URL

url = f"{BASE_URL}/sport/football/events/live"

response = requests.get(url, headers=HEADERS)

print("Status:", response.status_code)
print(response.text[:500])