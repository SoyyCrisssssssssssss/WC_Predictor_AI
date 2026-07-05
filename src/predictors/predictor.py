import joblib
import pandas as pd

from pathlib import Path

from src.engine.team_stats import TeamStats
from src.updater.elo_updater import EloUpdater
from src.engine.poisson_engine import PoissonEngine


class Predictor:

    def __init__(self):
        self.stats = TeamStats().calculate()
        self.elo = EloUpdater().update_all()

        self.model_path = Path("outputs/models/xgboost_match_model.pkl")
        self.xgb_bundle = joblib.load(self.model_path)

        self.xgb_model = self.xgb_bundle["model"]
        self.label_encoder = self.xgb_bundle["label_encoder"]
        self.feature_cols = self.xgb_bundle["feature_cols"]

    def _poisson_prediction(self, home, away):
        home_attack = self.stats[home]["gf"] / max(1, self.stats[home]["played"])
        away_attack = self.stats[away]["gf"] / max(1, self.stats[away]["played"])

        matrix = PoissonEngine.matrix(home_attack, away_attack)

        home_win = 0
        draw = 0
        away_win = 0

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):

                if i > j:
                    home_win += matrix[i][j]

                elif i == j:
                    draw += matrix[i][j]

                else:
                    away_win += matrix[i][j]

        return {
            "HOME_WIN": home_win,
            "DRAW": draw,
            "AWAY_WIN": away_win,
        }

    def _build_xgb_features(self, home, away, neutral=True):
        home_stats = self.stats[home]
        away_stats = self.stats[away]

        home_played = max(1, home_stats["played"])
        away_played = max(1, away_stats["played"])

        features = {
            "home_gf5": home_stats["gf"] / home_played,
            "away_gf5": away_stats["gf"] / away_played,
            "home_ga5": home_stats["ga"] / home_played,
            "away_ga5": away_stats["ga"] / away_played,
            "home_gf10": home_stats["gf"] / home_played,
            "away_gf10": away_stats["gf"] / away_played,
            "home_ga10": home_stats["ga"] / home_played,
            "away_ga10": away_stats["ga"] / away_played,
            "home_form5": 0,
            "away_form5": 0,
            "home_form10": 0,
            "away_form10": 0,
            "home_wins5": home_stats.get("wins", 0),
            "away_wins5": away_stats.get("wins", 0),
            "home_clean5": home_stats.get("clean_sheets", 0),
            "away_clean5": away_stats.get("clean_sheets", 0),
            "home_elo": self.elo.get(home, 1500),
            "away_elo": self.elo.get(away, 1500),
            "neutral": neutral,
        }

        X = pd.DataFrame([features])

        X["neutral"] = X["neutral"].astype(int)

        X["elo_diff"] = X["home_elo"] - X["away_elo"]
        X["gf5_diff"] = X["home_gf5"] - X["away_gf5"]
        X["ga5_diff"] = X["home_ga5"] - X["away_ga5"]
        X["form5_diff"] = X["home_form5"] - X["away_form5"]
        X["gf10_diff"] = X["home_gf10"] - X["away_gf10"]
        X["ga10_diff"] = X["home_ga10"] - X["away_ga10"]
        X["form10_diff"] = X["home_form10"] - X["away_form10"]
        X["wins5_diff"] = X["home_wins5"] - X["away_wins5"]
        X["clean5_diff"] = X["home_clean5"] - X["away_clean5"]

        X = X[self.feature_cols]

        return X

    def _xgboost_prediction(self, home, away, neutral=True):
        X = self._build_xgb_features(home, away, neutral)

        probabilities = self.xgb_model.predict_proba(X)[0]

        classes = self.label_encoder.inverse_transform(
            range(len(probabilities))
        )

        return {
            label: float(prob)
            for label, prob in zip(classes, probabilities)
        }

    def predict(self, home, away, neutral=True):

        if home not in self.stats:
            print(f"{home} no encontrado")
            return

        if away not in self.stats:
            print(f"{away} no encontrado")
            return

        poisson = self._poisson_prediction(home, away)
        xgboost = self._xgboost_prediction(home, away, neutral)

        print()
        print("=" * 50)
        print(f"{home} vs {away}")
        print("=" * 50)

        print("\nPoisson")
        print(f"Victoria {home}: {poisson['HOME_WIN'] * 100:.2f}%")
        print(f"Empate:          {poisson['DRAW'] * 100:.2f}%")
        print(f"Victoria {away}: {poisson['AWAY_WIN'] * 100:.2f}%")

        print("\nXGBoost")
        print(f"Victoria {home}: {xgboost.get('HOME_WIN', 0) * 100:.2f}%")
        print(f"Empate:          {xgboost.get('DRAW', 0) * 100:.2f}%")
        print(f"Victoria {away}: {xgboost.get('AWAY_WIN', 0) * 100:.2f}%")

        print("\nElo")
        print(home, self.elo.get(home, 1500))
        print(away, self.elo.get(away, 1500))

        return {
            "poisson": poisson,
            "xgboost": xgboost,
            "elo": {
                home: self.elo.get(home, 1500),
                away: self.elo.get(away, 1500),
            },
        }