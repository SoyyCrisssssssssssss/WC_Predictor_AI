import math

class PoissonPredictor:

    @staticmethod
    def probability(lmbda, goals):
        return (math.exp(-lmbda) * (lmbda ** goals)) / math.factorial(goals)

    @staticmethod
    def score_matrix(home_xg, away_xg, max_goals=6):

        matrix = []

        for home in range(max_goals + 1):

            row = []

            for away in range(max_goals + 1):

                p = (
                    PoissonPredictor.probability(home_xg, home)
                    *
                    PoissonPredictor.probability(away_xg, away)
                )

                row.append(p)

            matrix.append(row)

        return matrix

    @staticmethod
    def outcome_probabilities(matrix):

        home = 0
        draw = 0
        away = 0

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):

                if i > j:
                    home += matrix[i][j]

                elif i == j:
                    draw += matrix[i][j]

                else:
                    away += matrix[i][j]

        return home, draw, away