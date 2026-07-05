from src.simulation.simulator import Simulator

sim = Simulator()

result = sim.simulate(
    "Mexico",
    "Japan",
    neutral=True
)

print(result)