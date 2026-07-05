import joblib
import pandas as pd

from pathlib import Path


class MatchBuilder:

    def __init__(self):

        self.history = joblib.load(
            Path("src/ml/models/history.pkl")
        )

        self.elo = joblib.load(
            Path("src/ml/models/elo.pkl")
        )

    def build(self, home, away, neutral=False):

        home_elo = self.elo.rating(home)
        away_elo = self.elo.rating(away)

        features = {

            "home_gf5": self.history.average_gf(home, 5),
            "away_gf5": self.history.average_gf(away, 5),

            "home_ga5": self.history.average_ga(home, 5),
            "away_ga5": self.history.average_ga(away, 5),

            "home_gf10": self.history.average_gf(home, 10),
            "away_gf10": self.history.average_gf(away, 10),

            "home_ga10": self.history.average_ga(home, 10),
            "away_ga10": self.history.average_ga(away, 10),

            "home_form5": self.history.form(home, 5),
            "away_form5": self.history.form(away, 5),

            "home_form10": self.history.form(home, 10),
            "away_form10": self.history.form(away, 10),

            "home_wins5": self.history.wins(home, 5),
            "away_wins5": self.history.wins(away, 5),

            "home_clean5": self.history.clean_sheets(home, 5),
            "away_clean5": self.history.clean_sheets(away, 5),

            "home_elo": home_elo,
            "away_elo": away_elo,

            "elo_diff": home_elo - away_elo,

            "form_diff5":
                self.history.form(home, 5)
                - self.history.form(away, 5),

            "form_diff10":
                self.history.form(home, 10)
                - self.history.form(away, 10),

            "gf_diff5":
                self.history.average_gf(home, 5)
                - self.history.average_gf(away, 5),

            "ga_diff5":
                self.history.average_ga(home, 5)
                - self.history.average_ga(away, 5),

            "gf_diff10":
                self.history.average_gf(home, 10)
                - self.history.average_gf(away, 10),

            "ga_diff10":
                self.history.average_ga(home, 10)
                - self.history.average_ga(away, 10),

            "wins_diff5":
                self.history.wins(home, 5)
                - self.history.wins(away, 5),

            "neutral": int(neutral),
            "home_advantage": 0 if neutral else 1

        }

        return pd.DataFrame([features])