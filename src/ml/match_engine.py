from src.ml.predictor import MatchPredictor
from src.ml.goal_generator import GoalGenerator


class MatchEngine:

    def __init__(self):

        self.predictor = MatchPredictor()

        self.goals = GoalGenerator()

    def play(self, home, away, neutral=True):

        prediction, probs = self.predictor.predict(

            home,

            away,

            neutral

        )

        home_score, away_score = self.goals.generate(

            prediction,

            probs

        )

        if prediction == "HOME_WIN":

            winner = home

        elif prediction == "AWAY_WIN":

            winner = away

        else:

            if probs[0] >= probs[2]:

                winner = home
                home_score += 1

            else:

                winner = away
                away_score += 1

        return {

            "home": home,

            "away": away,

            "home_score": home_score,

            "away_score": away_score,

            "winner": winner,

            "prediction": prediction,

            "probabilities": probs

        }