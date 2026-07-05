import pandas as pd
import joblib

from pathlib import Path
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier


class Trainer:

    def __init__(self):
        self.data = Path("data/processed")
        self.models = Path("src/ml/models")
        self.models.mkdir(parents=True, exist_ok=True)

    def train(self):

        df = pd.read_csv(self.data / "features.csv")

        # Variable objetivo
        df["target"] = 1  # Empate

        df.loc[df["home_score"] > df["away_score"], "target"] = 2  # Gana local
        df.loc[df["home_score"] < df["away_score"], "target"] = 0  # Gana visitante
        df["date"] = pd.to_datetime(df["date"])

        # Separar entrenamiento y prueba por fecha
        train = df[df["date"] < "2019-01-01"]
        test = df[df["date"] >= "2019-01-01"]

        features = [
            "home_gf5",
            "away_gf5",
            "home_ga5",
            "away_ga5",
            "home_gf10",
            "away_gf10",
            "home_ga10",
            "away_ga10",
            "home_form5",
            "away_form5",
            "home_form10",
            "away_form10",
            "home_wins5",
            "away_wins5",
            "home_clean5",
            "away_clean5",
            "home_elo",
            "away_elo",
            "elo_diff",
            "form_diff5",
            "form_diff10",
            "gf_diff5",
            "ga_diff5",
            "gf_diff10",
            "ga_diff10",
            "wins_diff5",
            "neutral"
        ]

        X_train = train[features]
        y_train = train["target"]

        X_test = test[features]
        y_test = test["target"]

        model = XGBClassifier(
            objective="multi:softprob",
            num_class=3,
            n_estimators=300,
            learning_rate=0.05,
            max_depth=6,
            random_state=42
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)

        print(f"Accuracy: {accuracy:.4f}")

        joblib.dump(
            model,
            self.models / "result_model.pkl"
        )

        joblib.dump(
            list(X_train.columns),
            self.models / "feature_columns.pkl"
        )
                        
        print(f"Entrenamiento: {len(train):,} partidos")
        print(f"Prueba: {len(test):,} partidos")


        print("Modelo guardado correctamente.")
        