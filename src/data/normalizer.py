class Normalizer:

    @staticmethod
    def tournament(event):

        tournament = event["tournament"]

        return {

            "id": tournament["id"],

            "name": tournament["name"],

            "slug": tournament["slug"],

            "category": tournament["category"]["name"],

            "country": tournament["category"]["country"].get("name", "")
        }

    @staticmethod
    def season(event):

        season = event["season"]

        return {

            "id": season["id"],

            "name": season["name"],

            "year": season["year"],

            "tournament_id": event["tournament"]["id"]
        }
    @staticmethod
    def match(event):

        return {

            "api_id": event["id"],

            "tournament_id": event["tournament"]["id"],

            "season_id": event["season"]["id"],

            "date": event["startTimestamp"],

            "status": event["status"]["description"],

            "home": event["homeTeam"]["name"],

            "away": event["awayTeam"]["name"],

            "home_score": event["homeScore"]["current"],

            "away_score": event["awayScore"]["current"]
        }