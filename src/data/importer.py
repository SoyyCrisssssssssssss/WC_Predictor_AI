import pandas as pd
from pathlib import Path

class MatchImporter:

    def __init__(self):

        self.file = Path("data/raw/matches.csv")

    def load(self):

        if not self.file.exists():
            raise FileNotFoundError(
                f"No existe {self.file}"
            )

        return pd.read_csv(self.file)