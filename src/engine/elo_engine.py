from math import pow


class EloEngine:

    K = 35

    HOME_ADVANTAGE = 70


    @staticmethod
    def expected_score(home_elo, away_elo):

        return 1 / (
            1 + pow(
                10,
                ((away_elo - (home_elo + EloEngine.HOME_ADVANTAGE)) / 400)
            )
        )


    @staticmethod
    def update(home_elo, away_elo, home_score, away_score):

        expected = EloEngine.expected_score(home_elo, away_elo)

        if home_score > away_score:
            actual = 1

        elif home_score == away_score:
            actual = 0.5

        else:
            actual = 0

        goal_diff = abs(home_score - away_score)

        multiplier = 1 + (goal_diff * 0.25)

        new_home = home_elo + (
            EloEngine.K *
            multiplier *
            (actual - expected)
        )

        new_away = away_elo - (
            EloEngine.K *
            multiplier *
            (actual - expected)
        )

        return round(new_home, 2), round(new_away, 2)