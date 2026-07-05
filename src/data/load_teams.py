from src.data.database_manager import DatabaseManager
from src.models.team import Team

db = DatabaseManager()

equipos = [

    Team("Argentina"),
    Team("Brasil"),
    Team("España"),
    Team("Francia"),
    Team("Alemania"),
    Team("Portugal"),
    Team("México"),
    Team("Ecuador")

]

for equipo in equipos:

    db.insert_team(equipo)

print(db.get_teams())

db.close()