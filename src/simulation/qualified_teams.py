class QualifiedTeams:

    def __init__(self):

        self.teams = {}
        self.best_thirds = []

    def add(self, slot, team):

        self.teams[slot] = team

    def get(self, slot):

        return self.teams.get(slot)

    def all(self):

        return self.teams

    def __contains__(self, slot):

        return slot in self.teams

    def set_best_thirds(self, teams):

        self.best_thirds = teams

    def get_best_thirds(self):

        return self.best_thirds