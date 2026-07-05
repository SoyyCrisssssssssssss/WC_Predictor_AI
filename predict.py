from src.predictors.predictor import Predictor


def main():
    predictor = Predictor()

    predictor.predict(
        "Paraguay",
        "Germany",
        neutral=True,
    )


if __name__ == "__main__":
    main()