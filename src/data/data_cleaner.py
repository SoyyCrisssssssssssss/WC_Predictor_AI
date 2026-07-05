import pandas as pd
from pathlib import Path


class DataCleaner:

    def __init__(self):

        self.raw = Path("data/raw")
        self.processed = Path("data/processed")

        self.processed.mkdir(exist_ok=True)

    def clean_results(self):

        df = pd.read_csv(self.raw / "results.csv")
        former = pd.read_csv(self.raw / "former_names.csv", encoding="utf-8")

        print("Partidos originales:", len(df))

        df.drop_duplicates(inplace=True)
        df.dropna(inplace=True)

        df["date"] = pd.to_datetime(df["date"])
        df.sort_values("date", inplace=True)

        mapping = dict(zip(former["former"], former["current"]))

        df["home_team"] = df["home_team"].replace(mapping)
        df["away_team"] = df["away_team"].replace(mapping)

        df.to_csv(
            self.processed / "results_clean.csv",
            index=False
        )

        print("Partidos limpios:", len(df))

        return df