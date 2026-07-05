import pandas as pd
from pathlib import Path
from src.engine.team_history import TeamHistory
from src.engine.elo import Elo
import joblib



class FeatureBuilder:

    def __init__(self):

        self.data = Path("data/processed")
        self.models = Path("src/ml/models")

        self.df = pd.read_csv(self.data / "results_clean.csv")

        # Cargar el estado ya construido
        self.history = joblib.load(self.models / "history.pkl")
        self.elo = joblib.load(self.models / "elo.pkl")

        # =========================
        # TRAINING PIPELINE
        # =========================
    def build(self):

        features = []

        self.df = self.df.sort_values("date")

        for _, row in self.df.iterrows():

            home = row["home_team"]
            away = row["away_team"]

            home_elo = self.elo.rating(home)
            away_elo = self.elo.rating(away)

            features.append({

                "home_gf5": self.history.average_gf(home,5),
                "away_gf5": self.history.average_gf(away,5),

                "home_ga5": self.history.average_ga(home,5),
                "away_ga5": self.history.average_ga(away,5),

                "home_form5": self.history.form(home,5),
                "away_form5": self.history.form(away,5),

                "home_wins5": self.history.wins(home,5),
                "away_wins5": self.history.wins(away,5),

                "home_clean5": self.history.clean_sheets(home,5),
                "away_clean5": self.history.clean_sheets(away,5),

                "home_elo": home_elo,
                "away_elo": away_elo,

                "neutral": row["neutral"],
                "home_advantage": 0 if row["neutral"] else 1,

                "elo_diff": home_elo - away_elo,
                "form_diff5": self.history.form(home,5) - self.history.form(away,5),
                "gf_diff5": self.history.average_gf(home,5) - self.history.average_gf(away,5),
                "ga_diff5": self.history.average_ga(home,5) - self.history.average_ga(away,5),
                "wins_diff5": self.history.wins(home,5) - self.history.wins(away,5),
            })

            # update history
            if row["home_score"] > row["away_score"]:
                hr, ar = "W", "L"
            elif row["home_score"] < row["away_score"]:
                hr, ar = "L", "W"
            else:
                hr, ar = "D", "D"

            self.history.add_match(home, away, row["home_score"], row["away_score"], hr,
                                   row["date"], row["tournament"], row["neutral"])

            self.history.add_match(away, home, row["away_score"], row["home_score"], ar,
                                   row["date"], row["tournament"], row["neutral"])

            self.elo.update(home, away,
                            row["home_score"], row["away_score"],
                            row["tournament"])

        features = pd.DataFrame(features)

        features.to_csv(self.data / "features.csv", index=False)

        return features

    # =========================
    # REAL TIME INFERENCE
    # =========================
    def build_match(self, home, away, neutral=True):

        home_elo = self.elo.rating(home)
        away_elo = self.elo.rating(away)

        return {

            "home_gf5": self.history.average_gf(home,5),
            "away_gf5": self.history.average_gf(away,5),

            "home_ga5": self.history.average_ga(home,5),
            "away_ga5": self.history.average_ga(away,5),

            "home_form5": self.history.form(home,5),
            "away_form5": self.history.form(away,5),

            "home_wins5": self.history.wins(home,5),
            "away_wins5": self.history.wins(away,5),

            "home_clean5": self.history.clean_sheets(home,5),
            "away_clean5": self.history.clean_sheets(away,5),

            "home_elo": home_elo,
            "away_elo": away_elo,

            "neutral": neutral,
            "home_advantage": 0 if neutral else 1,

            "elo_diff": home_elo - away_elo,
            "form_diff5": self.history.form(home,5) - self.history.form(away,5),
            "gf_diff5": self.history.average_gf(home,5) - self.history.average_gf(away,5),
            "ga_diff5": self.history.average_ga(home,5) - self.history.average_ga(away,5),
            "wins_diff5": self.history.wins(home,5) - self.history.wins(away,5),
        }