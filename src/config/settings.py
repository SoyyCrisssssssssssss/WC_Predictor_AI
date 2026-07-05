from pathlib import Path

# Carpeta principal del proyecto
BASE_DIR = Path(__file__).resolve().parents[2]

# Carpetas de datos
DATA_DIR = BASE_DIR / "data"
RAW_DATA = DATA_DIR / "raw"
PROCESSED_DATA = DATA_DIR / "processed"
HISTORICAL_DATA = DATA_DIR / "historical"

# Crear carpetas automáticamente
for folder in [RAW_DATA, PROCESSED_DATA, HISTORICAL_DATA]:
    folder.mkdir(parents=True, exist_ok=True)

# Configuración general
RANDOM_SEED = 42

# Número inicial de simulaciones
MONTE_CARLO_SIMULATIONS = 100000

# Año del Mundial
WORLD_CUP_YEAR = 2026