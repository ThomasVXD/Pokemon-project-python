import sqlite3

from config import DATABASE_PATH


def execute(query, parameters=()):
    """Voert een wijziging uit en geeft het id van een nieuwe rij terug."""
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute(query, parameters)
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


def fetch_all(query, parameters=()):
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        cursor = connection.cursor()
        cursor.execute(query, parameters)
        return cursor.fetchall()
    finally:
        connection.close()


def create_tables():
    execute("""CREATE TABLE IF NOT EXISTS teams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        format TEXT NOT NULL)""")
    execute("""CREATE TABLE IF NOT EXISTS pokemon (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_id INTEGER NOT NULL REFERENCES teams(id),
        species TEXT NOT NULL,
        item TEXT, ability TEXT, tera_type TEXT,
        evs TEXT, nature TEXT, moves TEXT)""")
