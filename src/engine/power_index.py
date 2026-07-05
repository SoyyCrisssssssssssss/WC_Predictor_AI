class PowerIndex:

    @staticmethod
    def calculate(team):

        score = (

            team["elo"] * 0.40 +

            team["attack"] * 150 * 0.20 +

            team["defense"] * 150 * 0.20 +

            team["form"] * 100 * 0.10 +

            (100 - team["fatigue"] * 100) * 0.10

        )

        return round(score,2)