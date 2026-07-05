import requests
import json

from src.config.config import BASE_URL, HEADERS

url = f"{BASE_URL}/sport/football/events/live"

response = requests.get(url, headers=HEADERS)

data = response.json()

for event in data["events"]:

    print("=" * 60)

    print(json.dumps(
        {
            "tournament": event.get("tournament"),
            "season": event.get("season"),
            "status": event.get("status"),
            "home": event["homeTeam"]["name"],
            "away": event["awayTeam"]["name"]
        },
        indent=4
    ))

    break