from dataclasses import dataclass

@dataclass
class Match:

    home: str

    away: str

    home_score: int = 0

    away_score: int = 0

    home_xg: float = 0

    away_xg: float = 0

    competition: str = ""

    date: str = ""