import joblib

from pathlib import Path

from src.predictor.match_builder import MatchBuilder


class MatchPredictor:

    def __init__(self):

        model_data = joblib.load(
            Path("outputs/models/xgboost_match_model.pkl")
        )

        self.model = model_data["model"]

        self.encoder = model_data["label_encoder"]

        self.features = model_data["feature_cols"]

        self.builder = MatchBuilder()

    def predict(self, home, away, neutral=True):

        data = self.builder.build(
            home,
            away,
            neutral
        )

        X = [[data[c] for c in self.features]]

        probs = self.model.predict_proba(X)[0]

        prediction = self.encoder.inverse_transform(
            [probs.argmax()]
        )[0]

        return prediction, probs