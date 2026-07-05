import pandas as pd

from pathlib import Path

from src.ratings.elo import EloCalculator


class EloUpdater:

    def __init__(self):
        self.data_path = Path("data/processed/results_clean.csv")
        self.ratings = {}

    def get_rating(self, team):
        return self.ratings.get(team, EloCalculator.BASE_ELO)

    def get_result(self, goals_for, goals_against):
        if goals_for > goals_against:
            return 1

        if goals_for < goals_against:
            return 0

        return 0.5

    def update_match(self, home, away, home_score, away_score):
        home_elo = self.get_rating(home)
        away_elo = self.get_rating(away)

        home_result = self.get_result(home_score, away_score)
        away_result = self.get_result(away_score, home_score)

        new_home_elo = EloCalculator.update(
            home_elo,
            away_elo,
            home_result,
        )

        new_away_elo = EloCalculator.update(
            away_elo,
            home_elo,
            away_result,
        )

        self.ratings[home] = new_home_elo
        self.ratings[away] = new_away_elo

    def update_all(self):
        df = pd.read_csv(self.data_path)

        df["date"] = pd.to_datetime(df["date"])
        df = df.sort_values("date")

        for _, row in df.iterrows():
            self.update_match(
                row["home_team"],
                row["away_team"],
                int(row["home_score"]),
                int(row["away_score"]),
            )

        return self.ratings