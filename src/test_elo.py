from src.ratings.elo import EloCalculator

mexico = 1850

ecuador = 1820

print("México:", mexico)

print("Ecuador:", ecuador)

nuevo = EloCalculator.update(

    mexico,

    ecuador,

    1

)

print()

print("Nuevo Elo México")

print(nuevo)