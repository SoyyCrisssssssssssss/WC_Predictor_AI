from src.updater.elo_updater import EloUpdater

ratings = EloUpdater().update_all()

print()

print("===== ELO ACTUAL =====")

for team, elo in sorted(ratings.items(), key=lambda x: x[1], reverse=True):

    print(f"{team:25} {elo:.2f}")