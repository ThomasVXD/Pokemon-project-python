from domain.pokemon import Pokemon


def parse_pokemon(block, team_id):
    """Zet één blok Showdown-tekst om naar een Pokemon-object."""
    lines = [line.strip() for line in block.split("\n") if line.strip()]
    name, _, item = lines[0].partition(" @ ")
    name = name.replace(" (M)", "").replace(" (F)", "").strip()
    if name.endswith(")"):  # "Bijnaam (Soort)"
        name = name[name.rfind("(") + 1:-1]
    pokemon = Pokemon(0, team_id, name, item.strip())
    moves = []
    for line in lines[1:]:
        if line.startswith("Ability: "):
            pokemon.ability = line[len("Ability: "):]
        elif line.startswith("Tera Type: "):
            pokemon.tera_type = line[len("Tera Type: "):]
        elif line.startswith("EVs: "):
            pokemon.evs = line[len("EVs: "):]
        elif line.endswith(" Nature"):
            pokemon.nature = line[:-len(" Nature")]
        elif line.startswith("- "):
            moves.append(line[2:])
    pokemon.moves = " / ".join(moves)
    return pokemon


def parse_team(text, team_id):
    blocks = text.split("\n\n")
    return [parse_pokemon(block, team_id) for block in blocks
            if block.strip() and not block.strip().startswith("===")]
