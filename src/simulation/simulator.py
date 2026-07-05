from src.ml.feature_builder import FeatureBuilder
from src.predictor.predictor import Predictor
from src.simulation.score_generator import ScoreGenerator
from src.simulation.penalty_shootout import PenaltyShootout
import random
from src.ml.feature_builder import FeatureBuilder


class Simulator:

    def __init__(self, seed=None):

        self.feature_builder = FeatureBuilder()
        self.predictor = Predictor()
        self.generator = ScoreGenerator()
        self.penalties = PenaltyShootout()

        self.seed = seed
        if seed is not None:
            random.seed(seed)

    def simulate(self, home, away, neutral=True, knockout=False):

        # 1. FEATURES EN TIEMPO REAL
        features = self.feature_builder.build_match(
            home,
            away,
            neutral
        )

        # 2. PREDICCIÓN ML
        probabilities = self.predictor.predict(features)

        home_score, away_score = self.generator.generate(
            features,
            probabilities
        )

        penalties = False
        winner = None

        # 4. RESULTADO
        if knockout and home_score == away_score:

            penalties = True
            winner = self.penalties.resolve(
                home,
                away,
                features
            )

        else:
            if home_score > away_score:
                winner = home
            elif away_score > home_score:
                winner = away

        return {

            "home_team": home,
            "away_team": away,

            "probabilities": probabilities,

            "home_score": home_score,
            "away_score": away_score,

            "winner": winner,
            "penalties": penalties
        }