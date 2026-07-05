class TournamentEngine:

    def play_round(self, matches):

        winners = []

        for home, away in matches:

            result = self.simulator.simulate(home, away)

            winner = ...

            winners.append(winner)

        return winners