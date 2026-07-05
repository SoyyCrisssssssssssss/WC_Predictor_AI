import random


class GoalGenerator:

    def generate(self, prediction, probs):

        home_prob = probs[0]
        draw_prob = probs[1]
        away_prob = probs[2]

        confidence = max(home_prob, away_prob)

        if confidence >= 0.75:
            goals = [2, 3, 4]

        elif confidence >= 0.60:
            goals = [1, 2, 3]

        else:
            goals = [1, 1, 2]

        if prediction == "HOME_WIN":

            hg = random.choice(goals)
            ag = random.randint(0, hg - 1)

        elif prediction == "AWAY_WIN":

            ag = random.choice(goals)
            hg = random.randint(0, ag - 1)

        else:

            g = random.choice([0, 1, 2])

            hg = g
            ag = g

        return hg, ag