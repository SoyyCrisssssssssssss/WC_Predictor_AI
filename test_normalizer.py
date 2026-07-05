import requests

from src.config.config import BASE_URL, HEADERS
from src.data.normalizer import Normalizer

url = f"{BASE_URL}/sport/football/events/live"

data = requests.get(url, headers=HEADERS).json()

event = data["events"][0]

print(Normalizer.tournament(event))
print()
print(Normalizer.season(event))