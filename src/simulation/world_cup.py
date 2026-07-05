from src.data.world_cup_groups import GROUPS
from src.simulation.group_simulator import GroupSimulator
from src.simulation.qualifiers import Qualifiers
from src.simulation.knockout_builder import KnockoutBuilder
from src.simulation.knockout_simulator import KnockoutSimulator


class WorldCupSimulator:

    def __init__(self):

        self.group = GroupSimulator()
        self.qualifiers = Qualifiers()
        self.builder = KnockoutBuilder()
        self.knockout = KnockoutSimulator()

    def simulate(self):

        print("\n==============================")
        print("   FIFA WORLD CUP 2026")
        print("==============================\n")

        all_tables = {}

        for group_name, teams in GROUPS.items():

            print(f"\n========== GRUPO {group_name} ==========\n")

            result = self.group.simulate(
                group_name,
                teams
            )

            all_tables[group_name] = result["table"]

            for team in result["table"]:

                print(
                    f"{team['team']:<25}"
                    f"{team['points']} pts   "
                    f"DG {team['gd']:>3}"
                )

        qualified = self.qualifiers.classify(all_tables)
        round32 = self.builder.build(qualified)
        knockout = self.knockout.play_knockout(round32)

        print("\n==============================")
        print("ROUND OF 32")
        print("==============================")

        for m in knockout["round32"]:

            print(

                f"{m['home']} "

                f"{m['home_score']}-{m['away_score']} "

                f"{m['away']}"

                f" -> {m['winner']}"

            )

        print("\n==============================")
        print("ROUND OF 16")
        print("==============================")

        for m in knockout["round16"]:

            print(

                f"{m['home']} "

                f"{m['home_score']}-{m['away_score']} "

                f"{m['away']}"

                f" -> {m['winner']}"

            )

        print("\n==============================")
        print("QUARTERFINALS")
        print("==============================")

        for m in knockout["quarterfinals"]:

            print(

                f"{m['home']} "

                f"{m['home_score']}-{m['away_score']} "

                f"{m['away']}"

                f" -> {m['winner']}"

            )

        print("\n==============================")
        print("SEMIFINALS")
        print("==============================")

        for m in knockout["semifinals"]:

            print(

                f"{m['home']} "

                f"{m['home_score']}-{m['away_score']} "

                f"{m['away']}"

                f" -> {m['winner']}"

            )

        print("\n==============================")
        print("FINAL")
        print("==============================")

        for m in knockout["final"]:

            print(

                f"{m['home']} "

                f"{m['home_score']}-{m['away_score']} "

                f"{m['away']}"

                f" -> {m['winner']}"

            )

        print("\n🏆 CAMPEÓN DEL MUNDIAL")

        print(knockout["champion"])