from src.engine.team_stats import TeamStats

stats = TeamStats().calculate()

for team in sorted(stats.keys()):
    print(team)