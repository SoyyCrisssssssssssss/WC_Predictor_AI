def expected_goals(home, away):

    attack_factor = home.attack / max(away.defense, 1)

    elo_factor = home.elo / max(away.elo, 1)

    form_factor = 1 + ((home.form - away.form) / 100)

    xg = 1.35 * attack_factor * elo_factor * form_factor

    return round(max(0.2, min(xg, 4.0)), 2)