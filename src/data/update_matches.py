import requests

from src.config.config import BASE_URL, HEADERS
from src.data.database_manager import DatabaseManager
from src.data.normalizer import Normalizer


def main():

    db = DatabaseManager()
    db.create_tables()

    url = f"{BASE_URL}/sport/football/events/live"

    try:

        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        data = response.json()

        events = data.get("events", [])

        print(f"Partidos encontrados: {len(events)}")

        for event in events:

            t = Normalizer.tournament(event)
            s = Normalizer.season(event)
            m = Normalizer.match(event)

            db.insert_tournament(t)
            db.insert_season(s)
            db.insert_match_api(m)

        print("\n✅ Base de datos actualizada correctamente.")

    except Exception as e:

        print(f"\n❌ Error: {e}")

    finally:

        db.close()


if __name__ == "__main__":
    main()