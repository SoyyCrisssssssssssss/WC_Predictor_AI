import math


class PoissonEngine:

    @staticmethod
    def probability(lmbda, goals):

        return (math.exp(-lmbda) * (lmbda ** goals)) / math.factorial(goals)

    @staticmethod
    def matrix(home_attack, away_attack, max_goals=6):

        matrix = []

        for home in range(max_goals + 1):

            row = []

            for away in range(max_goals + 1):

                p = (
                    PoissonEngine.probability(home_attack, home)
                    *
                    PoissonEngine.probability(away_attack, away)
                )

                row.append(p)

            matrix.append(row)

        return matrix