class EloCalculator:

    BASE_ELO = 1500

    K = 20

    @staticmethod
    def expected_score(team_a, team_b):

        return 1 / (1 + 10 ** ((team_b - team_a) / 400))

    @staticmethod
    def update(team_a, team_b, result):

        expected = EloCalculator.expected_score(team_a, team_b)

        new_rating = team_a + EloCalculator.K * (result - expected)

        return round(new_rating, 2)
        K_FACTORS = {
        "FIFA World Cup": 60,
        "World Cup": 60,
        "UEFA Euro": 50,
        "Copa América": 50,
        "UEFA Nations League": 35,
        "CONCACAF Nations League": 35,
        "African Cup of Nations": 40,
        "AFC Asian Cup": 40,
        "World Cup qualification": 40,
        "Friendly": 20,
}