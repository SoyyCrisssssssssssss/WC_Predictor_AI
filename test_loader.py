from src.predictor.history_loader import HistoryLoader

loader = HistoryLoader()

history, elo = loader.load()

print("México:", elo.rating("Mexico"))
print("Japón:", elo.rating("Japan"))

print(history.last_matches("Mexico", 5))