from src.engine.elo_engine import EloEngine

mexico = 1850
portugal = 1915

nuevo_mexico, nuevo_portugal = EloEngine.update(
    mexico,
    portugal,
    2,
    1
)

print("México:", nuevo_mexico)
print("Portugal:", nuevo_portugal)