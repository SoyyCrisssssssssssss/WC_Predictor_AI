from src.engine.power_index import PowerIndex

mexico = {

    "elo":1855,

    "attack":0.82,

    "defense":0.79,

    "form":0.90,

    "fatigue":0.15

}

print(PowerIndex.calculate(mexico))