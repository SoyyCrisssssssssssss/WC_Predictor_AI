import random
import numpy as np


class ScoreGenerator:

    def expected_goals(self, features, probabilities):

        # Ataque
        home_attack = features["home_gf5"]
        away_attack = features["away_gf5"]

        # Defensa rival
        home_defense = features["away_ga5"]
        away_defense = features["home_ga5"]

        # Base de goles esperados
        home_lambda = (home_attack + home_defense) / 2
        away_lambda = (away_attack + away_defense) / 2

        # Ajuste por Elo
        elo_diff = features["elo_diff"]
        home_lambda += elo_diff / 1200
        away_lambda -= elo_diff / 1200

        # Ajuste por forma
        home_lambda += features["form_diff5"] * 0.3
        away_lambda -= features["form_diff5"] * 0.3
        # -----------------------------
        # Ajuste usando el modelo XGBoost
        # -----------------------------

        home_factor = (probabilities["home_win"] - 33.33) / 100
        away_factor = (probabilities["away_win"] - 33.33) / 100

        home_lambda *= (1 + home_factor * 0.50)
        away_lambda *= (1 + away_factor * 0.50)

        # Ventaja local
        if features["home_advantage"] == 1:
            home_lambda += 0.15

        # Ruido aleatorio
        home_lambda += random.uniform(-0.15, 0.15)
        away_lambda += random.uniform(-0.15, 0.15)

        # Evitar negativos
        home_lambda = max(home_lambda, 0.2)
        away_lambda = max(away_lambda, 0.2)

        return home_lambda, away_lambda

    def generate(self, features, probabilities):

        home_lambda, away_lambda = self.expected_goals(features, probabilities)

        home_goals = np.random.poisson(home_lambda)
        away_goals = np.random.poisson(away_lambda)

        return int(home_goals), int(away_goals)