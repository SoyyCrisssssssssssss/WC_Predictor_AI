from src.predictors.poisson import PoissonPredictor

home_xg = 1.75
away_xg = 0.95

matrix = PoissonPredictor.score_matrix(home_xg, away_xg)

home, draw, away = PoissonPredictor.outcome_probabilities(matrix)

print(f"Local : {home*100:.2f}%")
print(f"Empate: {draw*100:.2f}%")
print(f"Visita : {away*100:.2f}%")