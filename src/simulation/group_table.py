class GroupTable:

    def __init__(self, group, teams):

        self.table = {}

        for team in teams:

            self.table[team] = {

                "team": team,
                "group": group,

                "played": 0,
                "wins": 0,
                "draws": 0,
                "losses": 0,

                "gf": 0,
                "ga": 0,
                "gd": 0,

                "points": 0

            }

    def add_result(self, home, away, home_goals, away_goals):

        h = self.table[home]
        a = self.table[away]

        h["played"] += 1
        a["played"] += 1

        h["gf"] += home_goals
        h["ga"] += away_goals

        a["gf"] += away_goals
        a["ga"] += home_goals

        h["gd"] = h["gf"] - h["ga"]
        a["gd"] = a["gf"] - a["ga"]

        if home_goals > away_goals:

            h["wins"] += 1
            h["points"] += 3
            a["losses"] += 1

        elif away_goals > home_goals:

            a["wins"] += 1
            a["points"] += 3
            h["losses"] += 1

        else:

            h["draws"] += 1
            a["draws"] += 1

            h["points"] += 1
            a["points"] += 1

    def standings(self):

        return sorted(

            self.table.values(),

            key=lambda x: (

                x["points"],
                x["gd"],
                x["gf"]

            ),

            reverse=True

        )