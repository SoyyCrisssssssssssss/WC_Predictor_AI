import sqlite3
from src.config.settings import DATA_DIR


class DatabaseManager:

    def __init__(self):
        self.db_path = DATA_DIR / "world_cup.db"
        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()

    # ==========================
    # CREAR TABLAS
    # ==========================

    def create_tables(self):

        # Equipos
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS teams(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            fifa_rank INTEGER,
            elo REAL,
            attack REAL,
            defense REAL,
            midfield REAL,
            goalkeeper REAL,
            form REAL,
            fatigue REAL
        )
        """)

        # Torneos
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tournaments(
            id INTEGER PRIMARY KEY,
            name TEXT,
            slug TEXT,
            category TEXT,
            country TEXT
        )
        """)

        # Temporadas
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS seasons(
            id INTEGER PRIMARY KEY,
            tournament_id INTEGER,
            year TEXT,
            name TEXT
        )
        """)

        # Partidos
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_id INTEGER UNIQUE,
            tournament_id INTEGER,
            season_id INTEGER,
            date TEXT,
            status TEXT,
            home TEXT,
            away TEXT,
            home_score INTEGER,
            away_score INTEGER
        )
        """)

        self.connection.commit()

    # ==========================
    # INSERTS
    # ==========================

    def insert_team(self, team):

        self.cursor.execute("""
        INSERT OR REPLACE INTO teams
        (name,fifa_rank,elo,attack,defense,midfield,goalkeeper,form,fatigue)
        VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            team.name,
            team.fifa_rank,
            team.elo,
            team.attack,
            team.defense,
            team.midfield,
            team.goalkeeper,
            team.form,
            team.fatigue
        ))

        self.connection.commit()

    def insert_tournament(self, t):

        self.cursor.execute("""
        INSERT OR IGNORE INTO tournaments
        VALUES (?,?,?,?,?)
        """, (
            t["id"],
            t["name"],
            t["slug"],
            t["category"],
            t["country"]
        ))

        self.connection.commit()

    def insert_season(self, s):

        self.cursor.execute("""
        INSERT OR IGNORE INTO seasons
        VALUES (?,?,?,?)
        """, (
            s["id"],
            s["tournament_id"],
            s["year"],
            s["name"]
        ))

        self.connection.commit()

    def insert_match_api(self, m):

        self.cursor.execute("""
        INSERT OR IGNORE INTO matches
        (api_id,tournament_id,season_id,date,status,home,away,home_score,away_score)
        VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            m["api_id"],
            m["tournament_id"],
            m["season_id"],
            m["date"],
            m["status"],
            m["home"],
            m["away"],
            m["home_score"],
            m["away_score"]
        ))

        self.connection.commit()

    # ==========================
    # CONSULTAS
    # ==========================

    def get_teams(self):

        self.cursor.execute("SELECT * FROM teams")
        return self.cursor.fetchall()

    def get_matches(self):

        self.cursor.execute("SELECT * FROM matches")
        return self.cursor.fetchall()

    # ==========================
    # CERRAR
    # ==========================

    def close(self):
        self.connection.close()