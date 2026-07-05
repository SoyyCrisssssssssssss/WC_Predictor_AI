import pandas as pd

from pathlib import Path


class TeamStats:

    def __init__(self):
        self.data_path = Path("data/processed/results_clean.csv")

    def calculate(self):
        df = pd.read_csv(self.data_path)

        stats = {}

        for _, row in df.iterrows():
            home = row["home_team"]
            away = row["away_team"]

            home_score = int(row["home_score"])
            away_score = int(row["away_score"])

            if home not in stats:
                stats[home] = self._empty_stats()

            if away not in stats:
                stats[away] = self._empty_stats()

            self._update_team(
                stats[home],
                goals_for=home_score,
                goals_against=away_score,
            )

            self._update_team(
                stats[away],
                goals_for=away_score,
                goals_against=home_score,
            )

        return stats

    def _empty_stats(self):
        return {
            "played": 0,
            "gf": 0,
            "ga": 0,
            "wins": 0,
            "draws": 0,
            "losses": 0,
            "clean_sheets": 0,
        }

    def _update_team(self, team_stats, goals_for, goals_against):
        team_stats["played"] += 1
        team_stats["gf"] += goals_for
        team_stats["ga"] += goals_against

        if goals_for > goals_against:
            team_stats["wins"] += 1
        elif goals_for == goals_against:
            team_stats["draws"] += 1
        else:
            team_stats["losses"] += 1

        if goals_against == 0:
            team_stats["clean_sheets"] += 1