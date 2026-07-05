class Elo:

    K_FACTORS = {
        "FIFA World Cup": 60,
        "World Cup qualification": 40,
        "UEFA Euro": 50,
        "UEFA Nations League": 35,
        "Copa América": 50,
        "CONCACAF Nations League": 35,
        "African Cup of Nations": 40,
        "AFC Asian Cup": 40,
        "Friendly": 20,
    }

    def __init__(self, initial_rating=1500):

        self.initial = initial_rating
        self.ratings = {}

    def rating(self, team):

        return self.ratings.get(team, self.initial)

    def expected(self, ra, rb):

        return 1 / (1 + 10 ** ((rb - ra) / 400))

    def get_k(self, tournament):

        if tournament is None:
            return 25

        tournament = str(tournament).lower()

        for name, value in self.K_FACTORS.items():
            if name.lower() in tournament:
                return value

        return 25

    def update(self, home, away, home_score, away_score, tournament):

        ra = self.rating(home)
        rb = self.rating(away)

        ea = self.expected(ra, rb)
        eb = self.expected(rb, ra)

        if home_score > away_score:
            sa, sb = 1, 0

        elif home_score < away_score:
            sa, sb = 0, 1

        else:
            sa, sb = 0.5, 0.5

        k = self.get_k(tournament)

        ra_new = ra + k * (sa - ea)
        rb_new = rb + k * (sb - eb)

        self.ratings[home] = ra_new
        self.ratings[away] = rb_new