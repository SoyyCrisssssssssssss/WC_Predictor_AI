from src.simulation.group_table import GroupTable

table = GroupTable(

    [
        "Mexico",
        "Japan",
        "Australia",
        "South Africa"
    ]

)

table.add_result(
    "Mexico",
    "Japan",
    2,
    1
)

table.add_result(
    "Australia",
    "South Africa",
    1,
    1
)

for team in table.standings():

    print(team)