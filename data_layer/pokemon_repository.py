from data_layer.database import execute, fetch_all
from domain.pokemon import Pokemon

COLUMNS = "id, team_id, species, item, ability, tera_type, evs, nature, moves"


def add_pokemon(p):
    return execute(
        "INSERT INTO pokemon (team_id, species, item, ability, tera_type, "
        "evs, nature, moves) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (p.team_id, p.species, p.item, p.ability, p.tera_type,
         p.evs, p.nature, p.moves))


def get_pokemon_of_team(team_id):
    rows = fetch_all(f"SELECT {COLUMNS} FROM pokemon WHERE team_id = ?",
                     (team_id,))
    return [Pokemon(*row) for row in rows]


def update_pokemon(p):
    execute(
        "UPDATE pokemon SET species = ?, item = ?, ability = ?, "
        "tera_type = ?, evs = ?, nature = ?, moves = ? WHERE id = ?",
        (p.species, p.item, p.ability, p.tera_type, p.evs, p.nature,
         p.moves, p.id))


def delete_pokemon(pokemon_id):
    execute("DELETE FROM pokemon WHERE id = ?", (pokemon_id,))


def search(species):
    """Geeft (teamnaam, pokémonnaam) voor elke overeenkomst."""
    return fetch_all(
        "SELECT t.name, p.species FROM pokemon p "
        "JOIN teams t ON t.id = p.team_id WHERE p.species LIKE ?",
        (f"%{species}%",))
