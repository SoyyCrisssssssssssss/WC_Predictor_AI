from src.simulation.match_builder import MatchBuilder

builder = MatchBuilder()

features = builder.build(
    "Mexico",
    "Japan",
    neutral=True
)

print(features)