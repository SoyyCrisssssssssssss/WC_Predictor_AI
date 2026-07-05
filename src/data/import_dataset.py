import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

results = pd.read_csv(DATA / "results.csv")
shootouts = pd.read_csv(DATA / "shootouts.csv")
former = pd.read_csv(DATA / "former_names.csv")
goals = pd.read_csv(DATA / "goalscorers.csv")

print("=" * 60)
print("DATASETS CARGADOS")
print("=" * 60)

print(f"Resultados : {len(results):,}")
print(f"Penales    : {len(shootouts):,}")
print(f"Nombres    : {len(former):,}")
print(f"Goleadores : {len(goals):,}")