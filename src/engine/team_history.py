from collections import defaultdict


class TeamHistory:

    def __init__(self):

        self.history = defaultdict(list)

    def add_match(
        self,
        team,
        opponent,
        goals_for,
        goals_against,
        result,
        date,
        tournament,
        neutral
    ):

        self.history[team].append({

            "opponent": opponent,
            "gf": goals_for,
            "ga": goals_against,
            "result": result,
            "date": date,
            "tournament": tournament,
            "neutral": neutral

        })

    def last_matches(self, team, n):

        return self.history[team][-n:]

    def average_gf(self, team, n):

        matches = self.last_matches(team, n)

        if len(matches) == 0:
            return 0

        return sum(m["gf"] for m in matches) / len(matches)

    def average_ga(self, team, n):

        matches = self.last_matches(team, n)

        if len(matches) == 0:
            return 0

        return sum(m["ga"] for m in matches) / len(matches)

    def form(self, team, n):

        matches = self.last_matches(team, n)

        if len(matches) == 0:
            return 0

        pts = 0

        for m in matches:

            if m["result"] == "W":
                pts += 3

            elif m["result"] == "D":
                pts += 1

        return pts / (len(matches) * 3)

    def wins(self, team, n):

        return sum(
            m["result"] == "W"
            for m in self.last_matches(team, n)
        )

    def clean_sheets(self, team, n):

        return sum(
            m["ga"] == 0
            for m in self.last_matches(team, n)
        )