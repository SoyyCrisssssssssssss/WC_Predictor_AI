from dataclasses import dataclass

@dataclass
class Team:

    name: str

    fifa_rank: int = 0

    elo: float = 1500

    attack: float = 0

    defense: float = 0

    midfield: float = 0

    goalkeeper: float = 0

    xg: float = 0

    xga: float = 0

    form: float = 0

    fatigue: float = 0

    power_index: float = 0