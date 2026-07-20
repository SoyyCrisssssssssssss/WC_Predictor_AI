from src.simulation.montecarlo import MonteCarloSimulator

simulator = MonteCarloSimulator()

print("\n==============================")
print("   PREDICTOR DE PARTIDOS")
print("==============================\n")

team1 = input("Equipo 1: ").strip()
team2 = input("Equipo 2: ").strip()

neutral = input("¿Cancha neutral? (S/N): ").strip().upper()

if neutral == "S":

    neutral = True

else:

    neutral = False

result = simulator.simulate(

    team1,

    team2,

    neutral=neutral,

    simulations=100000

)

print("\n==============================")
print("MONTE CARLO (100 000 PARTIDOS)")
print("==============================\n")

print(f"{team1} vs {team2}\n")

print(f"{team1}: {result['home_win']:.2f}%")

print(f"Empate: {result['draw']:.2f}%")

print(f"{team2}: {result['away_win']:.2f}%")

confidence = max(

    result["home_win"],

    result["draw"],

    result["away_win"]

)

print()


print("\n==============================")
print("MARCADORES MÁS PROBABLES")
print("==============================\n")

top_scores = result["scores"].most_common(10)

total = sum(result["scores"].values())

for (home_goals, away_goals), count in top_scores:

    percentage = count / total * 100

    print(

        f"{home_goals}-{away_goals}"

        f"    {percentage:.2f}%"

    )
print("\n==============================")
print("ESTADÍSTICAS")
print("==============================\n")

print(f"Ambos anotan (Sí): {result['both_score']:.2f}%")
print(f"Ambos anotan (No): {100-result['both_score']:.2f}%")

print()

print(f"Más de 1.5 goles : {result['over15']:.2f}%")
print(f"Más de 2.5 goles : {result['over25']:.2f}%")
print(f"Más de 3.5 goles : {result['over35']:.2f}%")

print()

print(f"Menos de 1.5 goles : {result['under15']:.2f}%")
print(f"Menos de 2.5 goles : {result['under25']:.2f}%")
print(f"Menos de 3.5 goles : {result['under35']:.2f}%")

print()

print(f"{team1} deja su portería en cero : {result['home_clean']:.2f}%")
print(f"{team2} deja su portería en cero : {result['away_clean']:.2f}%")

