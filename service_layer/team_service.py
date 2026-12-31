import csv

from data_layer import pokemon_repository, team_repository
from service_layer.showdown import parse_team

MAX_POKEMON = 6


def add_pokemon(pokemon):
    team = pokemon_repository.get_pokemon_of_team(pokemon.team_id)
    if len(team) >= MAX_POKEMON:
        raise ValueError("Een team heeft maximaal 6 Pokémon.")
    pokemon_repository.add_pokemon(pokemon)


def import_team(name, format, text):
    pokemon_list = parse_team(text, 0)
    if not 1 <= len(pokemon_list) <= MAX_POKEMON:
        raise ValueError("Geef 1 tot 6 Pokémon, met een lege regel ertussen.")
    team_id = team_repository.add_team(name, format)
    for pokemon in pokemon_list:
        pokemon.team_id = team_id
        pokemon_repository.add_pokemon(pokemon)
    return team_id


def showdown_text(team_id):
    pokemon_list = pokemon_repository.get_pokemon_of_team(team_id)
    return "\n\n".join(p.to_showdown() for p in pokemon_list)


def export_csv(filename):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["team", "format", "pokemon", "item", "ability",
                         "tera type", "evs", "nature", "moves"])
        for t in team_repository.get_teams():
            for p in pokemon_repository.get_pokemon_of_team(t.id):
                writer.writerow([t.name, t.format, p.species, p.item,
                                 p.ability, p.tera_type, p.evs, p.nature,
                                 p.moves])
