from src.data.database_manager import DatabaseManager

print("="*60)
print(" WORLD CUP AI PREDICTOR ")
print("="*60)

db = DatabaseManager()

db.create_tables()

db.close()

print("\nSistema iniciado correctamente.")