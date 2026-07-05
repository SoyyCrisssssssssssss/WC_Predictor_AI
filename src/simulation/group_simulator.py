from src.simulation.simulator import Simulator
from src.simulation.group_table import GroupTable


class GroupSimulator:

    def __init__(self):

        self.simulator = Simulator()
     

    def simulate(self, group_name, teams):

        table = GroupTable(group_name, teams)

        fixtures = [

            (teams[0], teams[1]),
            (teams[2], teams[3]),

            (teams[0], teams[2]),
            (teams[1], teams[3]),

            (teams[0], teams[3]),
            (teams[1], teams[2])

        ]

        results = []

        for home, away in fixtures:

            match = self.simulator.simulate(
                home,
                away,
                neutral=True
            )

            table.add_result(

                home,
                away,

                match["home_score"],
                match["away_score"]

            )

            results.append(match)

        standings = table.standings()

      

        return {

            "matches": results,

            "table": standings

        }