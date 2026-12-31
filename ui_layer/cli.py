import sqlite3

from data_layer import pokemon_repository, team_repository
from domain.pokemon import Pokemon
from service_layer import team_service

FIELDS = [("species", "Pokémon"), ("item", "Item"), ("ability", "Ability"),
          ("tera_type", "Tera type"), ("evs", "EVs"), ("nature", "Nature"),
          ("moves", "Moves (gescheiden door ' / ')")]


def ask(question):
    answer = ""
    while not answer:
        answer = input(f"{question}: ").strip()
    return answer


def choose_team():
    list_teams()
    team = team_repository.get_team(int(ask("Team-id")))
    if team is None:
        raise ValueError("Dat team bestaat niet.")
    return team


def choose_pokemon(team):
    pokemon_list = pokemon_repository.get_pokemon_of_team(team.id)
    for number, p in enumerate(pokemon_list, start=1):
        print(f"{number}. {p.species}")
    number = int(ask("Nummer van de Pokémon"))
    if not 1 <= number <= len(pokemon_list):
        raise ValueError("Ongeldig nummer.")
    return pokemon_list[number - 1]


def list_teams():
    for team in team_repository.get_teams():
        print(team)


def show_team():
    team = choose_team()
    print(f"\n=== {team.name} ===")
    print(team_service.showdown_text(team.id))


def new_team():
    team_id = team_repository.add_team(ask("Naam"), ask("Format (bv. gen9ou)"))
    print(f"Team aangemaakt met id {team_id}.")


def import_team():
    name = ask("Naam")
    format = ask("Format (bv. gen9ou)")
    print("Plak je team uit Showdown en typ daarna 'einde' op een nieuwe regel:")
    lines = []
    line = input()
    while line.strip().lower() != "einde":
        lines.append(line.strip())
        line = input()
    team_service.import_team(name, format, "\n".join(lines))
    print("Team opgeslagen.")


def new_pokemon():
    team = choose_team()
    pokemon = Pokemon(0, team.id, ask("Pokémon"))
    for field, label in FIELDS[1:]:
        setattr(pokemon, field, input(f"{label}: ").strip())
    team_service.add_pokemon(pokemon)
    print("Pokémon toegevoegd.")


def edit_pokemon():
    pokemon = choose_pokemon(choose_team())
    print("Druk op Enter om een waarde te behouden.")
    for field, label in FIELDS:
        value = input(f"{label} [{getattr(pokemon, field)}]: ").strip()
        if value:
            setattr(pokemon, field, value)
    pokemon_repository.update_pokemon(pokemon)
    print("Aangepast.")


def remove_pokemon():
    pokemon = choose_pokemon(choose_team())
    pokemon_repository.delete_pokemon(pokemon.id)
    print("Verwijderd.")


def remove_team():
    team = choose_team()
    if ask(f"'{team.name}' verwijderen? (j/n)").lower() == "j":
        team_repository.delete_team(team.id)
        print("Verwijderd.")


def search():
    results = pokemon_repository.search(ask("Zoek Pokémon"))
    for team_name, species in results:
        print(f"{species} zit in {team_name}")
    if not results:
        print("Niets gevonden.")


def export():
    filename = ask("Bestandsnaam (bv. teams.csv)")
    team_service.export_csv(filename)
    print(f"Rapport opgeslagen in {filename}.")


MENU = {
    "1": ("Teams tonen", list_teams),
    "2": ("Team bekijken (Showdown-formaat)", show_team),
    "3": ("Nieuw leeg team", new_team),
    "4": ("Team importeren uit Showdown", import_team),
    "5": ("Pokémon toevoegen", new_pokemon),
    "6": ("Pokémon aanpassen", edit_pokemon),
    "7": ("Pokémon verwijderen", remove_pokemon),
    "8": ("Team verwijderen", remove_team),
    "9": ("Zoeken op Pokémon", search),
    "10": ("Rapport naar CSV", export),
}


def run():
    while True:
        print("\n" + "=" * 30)
        for key, (label, _) in MENU.items():
            print(f"{key:>2}. {label}")
        print(" 0. Stoppen")
        choice = input("Keuze: ").strip()
        if choice == "0":
            break
        if choice not in MENU:
            print("Ongeldige keuze.")
            continue
        try:
            MENU[choice][1]()
        except ValueError as e:
            print(f"Ongeldige invoer: {e}")
        except (sqlite3.Error, OSError) as e:
            print(f"Fout: {e}")
