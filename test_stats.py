from src.engine.team_stats import TeamStats

stats = TeamStats().calculate()

for team, data in list(stats.items())[:10]:

    print(team)

    print(data)

    print("-"*40)