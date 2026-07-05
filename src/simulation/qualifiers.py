from src.simulation.qualified_teams import QualifiedTeams


class Qualifiers:

    def classify(self, standings):

        qualified = QualifiedTeams()

        first = []
        second = []
        third = []

        for group, table in standings.items():

            first.append(table[0])
            second.append(table[1])
            third.append(table[2])

            qualified.add(f"{group}1", table[0]["team"])
            qualified.add(f"{group}2", table[1]["team"])

        third = sorted(

            third,

            key=lambda x: (

                x["points"],
                x["gd"],
                x["gf"]

            ),

            reverse=True

        )

        best_third = third[:8]
        qualified.set_best_thirds(best_third)

        for team in best_third:

            qualified.add(f"3{team['group']}", team["team"])

        return qualified