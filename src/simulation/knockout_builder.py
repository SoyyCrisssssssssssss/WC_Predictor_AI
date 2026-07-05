from src.data.knockout_template import ROUND_OF_32


class KnockoutBuilder:

    def build(self, qualified):

        matches = []

        thirds = qualified.get_best_thirds().copy()

        for home_slot, away_slot in ROUND_OF_32:

            home = self.resolve(home_slot, qualified, thirds)
            away = self.resolve(away_slot, qualified, thirds)

            matches.append((home, away))

        return matches

    def resolve(self, slot, qualified, thirds):

        if slot in qualified:

            return qualified.get(slot)

        if slot.startswith("3"):

            team = thirds.pop(0)

            return team["team"]

        return slot