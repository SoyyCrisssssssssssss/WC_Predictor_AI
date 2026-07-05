import joblib


class GoalPredictor:

    def __init__(self):

        self.home_model = joblib.load(

            "models/home_goals.pkl"

        )

        self.away_model = joblib.load(

            "models/away_goals.pkl"

        )

    def predict(self, features):

        home = self.home_model.predict(features)[0]

        away = self.away_model.predict(features)[0]

        return home, away