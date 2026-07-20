from collections import Counter

from src.simulation.simulator import Simulator


class MonteCarloSimulator:

    def __init__(self):

        self.simulator = Simulator()

    def simulate(

        self,

        home,

        away,

        neutral=True,

        simulations=100000

    ):

        home_wins = 0
        draws = 0
        away_wins = 0
        both_score = 0

        over15 = 0
        over25 = 0
        over35 = 0

        home_clean = 0
        away_clean = 0

        scores = Counter()

        for _ in range(simulations):

            result = self.simulator.simulate(

                home,

                away,

                neutral=neutral

            )

            hs = result["home_score"]
            ag = result["away_score"]
            total_goals = hs + ag

            # Ambos anotan
            if hs > 0 and ag > 0:
                both_score += 1

            # Over de goles
            if total_goals > 1.5:
                over15 += 1

            if total_goals > 2.5:
                over25 += 1

            if total_goals > 3.5:
                over35 += 1

            # Portería en cero
            if ag == 0:
                home_clean += 1

            if hs == 0:
                away_clean += 1

            scores[(hs, ag)] += 1

            if hs > ag:

                home_wins += 1

            elif hs < ag:

                away_wins += 1

            else:

                draws += 1

        return {

            "home_win": home_wins / simulations * 100,

            "draw": draws / simulations * 100,

            "away_win": away_wins / simulations * 100,

            "scores": scores,
            "both_score": both_score / simulations * 100,

            "over15": over15 / simulations * 100,
            "over25": over25 / simulations * 100,
            "over35": over35 / simulations * 100,

            "under15": 100 - (over15 / simulations * 100),
            "under25": 100 - (over25 / simulations * 100),
            "under35": 100 - (over35 / simulations * 100),

            "home_clean": home_clean / simulations * 100,
            "away_clean": away_clean / simulations * 100,

        }