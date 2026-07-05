from src.engine.poisson_engine import PoissonEngine

matrix = PoissonEngine.matrix(
    home_attack=1.8,
    away_attack=1.2
)

for fila in matrix:
    print([round(x,4) for x in fila])