import joblib
import pandas as pd

from pathlib import Path

from src.engine.team_history import TeamHistory
from src.engine.elo import Elo


class StateBuilder:

    def __init__(self):

        self.data = Path("data/processed")
        self.models = Path("src/ml/models")

        self.history = TeamHistory()
        self.elo = Elo()

    def build(self):

        df = pd.read_csv(
            self.data / "results_clean.csv"
        )

        df = df.sort_values("date")

        for _, row in df.iterrows():

            home = row["home_team"]
            away = row["away_team"]

            if row["home_score"] > row["away_score"]:
                hr = "W"
                ar = "L"

            elif row["home_score"] < row["away_score"]:
                hr = "L"
                ar = "W"

            else:
                hr = "D"
                ar = "D"

            self.history.add_match(
                home,
                away,
                row["home_score"],
                row["away_score"],
                hr,
                row["date"],
                row["tournament"],
                row["neutral"]
            )

            self.history.add_match(
                away,
                home,
                row["away_score"],
                row["home_score"],
                ar,
                row["date"],
                row["tournament"],
                row["neutral"]
            )

            self.elo.update(
                home,
                away,
                row["home_score"],
                row["away_score"],
                row["tournament"]
            )

        joblib.dump(
            self.history,
            self.models / "history.pkl"
        )

        joblib.dump(
            self.elo,
            self.models / "elo.pkl"
        )

        print("Estado guardado correctamente.")