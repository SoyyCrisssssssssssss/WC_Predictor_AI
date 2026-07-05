from src.data.database_manager import DatabaseManager

db = DatabaseManager()

db.insert_match(
    "2026-06-26",
    "World Cup",
    "Round of 16",
    "México",
    "Ecuador",
    0,
    0
)

print("Partido agregado correctamente.")

db.close()