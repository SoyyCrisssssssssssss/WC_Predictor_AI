from src.predictor.history_loader import HistoryLoader
from src.predictor.match_builder import MatchBuilder
from src.predictor.predictor import Predictor

loader = HistoryLoader()

history, elo = loader.load()

builder = MatchBuilder(history, elo)

predictor = Predictor()

features = builder.build(
    home="Mexico",
    away="Japan",
    neutral=True
)

prediction = predictor.predict(features)

print("\nMéxico vs Japón\n")

print(prediction)