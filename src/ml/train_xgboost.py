import joblib
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from xgboost import XGBClassifier, plot_importance

from sklearn.calibration import CalibratedClassifierCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.preprocessing import LabelEncoder
from sklearn.utils.class_weight import compute_sample_weight


DATA_PATH = Path("data/processed/features.csv")
MODEL_PATH = Path("outputs/models/xgboost_match_model.pkl")


def create_target(row):
    if row["home_score"] > row["away_score"]:
        return "HOME_WIN"

    if row["home_score"] < row["away_score"]:
        return "AWAY_WIN"

    return "DRAW"


def main():
    print("Entré al main")
    df = pd.read_csv(DATA_PATH)

    df = df.dropna().copy()

    df["target"] = df.apply(create_target, axis=1)

    base_feature_cols = [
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
        "neutral",
        "home_advantage",
    ]

    X = df[base_feature_cols].copy()
    y = df["target"].copy()

    X["neutral"] = X["neutral"].astype(int)

    X["elo_diff"] = X["home_elo"] - X["away_elo"]
    X["gf5_diff"] = X["home_gf5"] - X["away_gf5"]
    X["ga5_diff"] = X["home_ga5"] - X["away_ga5"]
    X["form5_diff"] = X["home_form5"] - X["away_form5"]
    X["gf10_diff"] = X["home_gf10"] - X["away_gf10"]
    X["ga10_diff"] = X["home_ga10"] - X["away_ga10"]
    X["form10_diff"] = X["home_form10"] - X["away_form10"]
    X["wins5_diff"] = X["home_wins5"] - X["away_wins5"]
    X["clean5_diff"] = X["home_clean5"] - X["away_clean5"]

    feature_cols = list(X.columns)

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.2,
        random_state=42,
        stratify=y_encoded,
    )

    sample_weight = compute_sample_weight(
        class_weight="balanced",
        y=y_train,
    )

    base_model = XGBClassifier(

        objective="multi:softprob",
        eval_metric="mlogloss",

        random_state=42,
        n_jobs=-1
  )
    
    param_grid = {

        "n_estimators": [300, 500, 700, 900],

        "max_depth": [3, 4, 5, 6, 7],

        "learning_rate": [0.01, 0.02, 0.03, 0.05],

        "subsample": [0.7, 0.8, 0.9, 1.0],

        "colsample_bytree": [0.7, 0.8, 0.9, 1.0],

        "gamma": [0, 0.1, 0.2, 0.5],

        "min_child_weight": [1, 2, 3, 5]
    }

    search = RandomizedSearchCV(

        estimator=base_model,

        param_distributions=param_grid,

        n_iter=20,

        scoring="accuracy",

        cv=3,

        random_state=42,

        verbose=2,

        n_jobs=-1
    )

    search.fit(

        X_train,

        y_train,

        sample_weight=sample_weight

    )

    print("\n==============================")
    print("MEJORES HIPERPARÁMETROS")
    print("==============================")

    print(search.best_params_)
    print("\nMejor Accuracy CV:")
    print(search.best_score_)

    best_model = search.best_estimator_

    model = CalibratedClassifierCV(

        estimator=best_model,

        method="isotonic",

        cv=3,

    )

    model.fit(
        X_train,
        y_train,
        sample_weight=sample_weight,
    )

    print("\n==============================")
    print("IMPORTANCIA DE VARIABLES")
    print("==============================")

    base = model.calibrated_classifiers_[0].estimator

    importance = base.feature_importances_

    importance_df = pd.DataFrame({

        "Feature": feature_cols,

        "Importance": importance

    })

    importance_df = importance_df.sort_values(

        "Importance",

        ascending=False

    )

    print(importance_df)
    # Obtener el modelo XGBoost entrenado
    base = model.calibrated_classifiers_[0].estimator

    plt.figure(figsize=(12, 8))

    plot_importance(
        base,
        max_num_features=20,
        importance_type="gain"
    )

    plt.tight_layout()

    plt.savefig("outputs/models/feature_importance.png")

    plt.show()
    

    y_pred = model.predict(X_test)

    print("\nAccuracy:")
    print(accuracy_score(y_test, y_pred))

    print("\nClassification report:")
    print(
        classification_report(
            y_test,
            y_pred,
            target_names=label_encoder.classes_,
        )
    )

    print("\nConfusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "label_encoder": label_encoder,
            "feature_cols": feature_cols,
        },
        MODEL_PATH,
    )

    print(f"\nModelo guardado en: {MODEL_PATH}")


if __name__ == "__main__":
    main()