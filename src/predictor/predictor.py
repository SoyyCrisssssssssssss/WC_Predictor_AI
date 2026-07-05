import joblib
import pandas as pd
from pathlib import Path


class Predictor:

    def __init__(self):

        self.model = joblib.load(
            Path("src/ml/models/result_model.pkl")
        )

        self.columns = joblib.load(
            Path("src/ml/models/feature_columns.pkl")
        )

    def predict(self, features):

        X = pd.DataFrame([features])

        X = X.reindex(columns=self.columns, fill_value=0)

        probabilities = self.model.predict_proba(X)[0]

        return {
            "home_win": float(probabilities[2]),
            "draw": float(probabilities[1]),
            "away_win": float(probabilities[0])
        }