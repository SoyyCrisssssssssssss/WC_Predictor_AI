class TournamentTree:

    def create_round(self, teams):

        """
        Convierte una lista de equipos en partidos.

        Ejemplo:

        [A,B,C,D]

        ↓

        A vs B

        C vs D
        """

        matches = []

        for i in range(0, len(teams), 2):

            matches.append({

                "home": teams[i],

                "away": teams[i + 1]

            })

        return matches