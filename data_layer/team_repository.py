from data_layer.database import execute, fetch_all
from domain.team import Team


def add_team(name, format):
    return execute("INSERT INTO teams (name, format) VALUES (?, ?)",
                   (name, format))


def get_teams():
    rows = fetch_all("SELECT id, name, format FROM teams ORDER BY name")
    return [Team(*row) for row in rows]


def get_team(team_id):
    rows = fetch_all("SELECT id, name, format FROM teams WHERE id = ?",
                     (team_id,))
    return Team(*rows[0]) if rows else None


def delete_team(team_id):
    execute("DELETE FROM pokemon WHERE team_id = ?", (team_id,))
    execute("DELETE FROM teams WHERE id = ?", (team_id,))
