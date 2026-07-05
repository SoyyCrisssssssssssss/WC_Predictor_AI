class PowerIndex:

    @staticmethod
    def calculate(team):

        score = (
            team.attack * 0.25 +
            team.defense * 0.25 +
            team.midfield * 0.15 +
            team.goalkeeper * 0.10 +
            team.form * 0.15 +
            (team.elo / 2000) * 100 * 0.10
        )

        return round(score, 2)