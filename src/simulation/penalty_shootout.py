import random


class PenaltyShootout:

    def resolve(self, home, away, features):

        # Probabilidad base
        home_strength = 0.5

        # Ventaja por Elo
        home_strength += features["elo_diff"] / 4000

        # Ventaja por forma reciente
        home_strength += features["form_diff5"] * 0.10

        # Limitar para que nunca sea extrema
        home_strength = max(0.30, min(0.70, home_strength))

        if random.random() < home_strength:
            winner = home
        else:
            winner = away

        return winner