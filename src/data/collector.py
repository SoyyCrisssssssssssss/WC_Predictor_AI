from pathlib import Path
import pandas as pd
from datetime import datetime

class DataCollector:

    def __init__(self):

        self.today = datetime.today().strftime("%Y-%m-%d")

    def create_empty_database(self):

        teams = pd.DataFrame(columns=[
            "team",
            "fifa_rank",
            "elo",
            "attack",
            "defense",
            "midfield",
            "goalkeeper",
            "xg",
            "xga",
            "goals",
            "goals_allowed",
            "shots",
            "shots_on_target",
            "possession",
            "pass_accuracy",
            "corners",
            "yellow_cards",
            "red_cards",
            "form",
            "fatigue",
            "injuries"
        ])

        return teams

    def save_database(self, df, path):

        df.to_csv(path, index=False)

        print(f"Base de datos creada correctamente -> {path}")