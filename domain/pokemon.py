from dataclasses import dataclass


@dataclass
class Pokemon:
    id: int
    team_id: int
    species: str
    item: str = ""
    ability: str = ""
    tera_type: str = ""
    evs: str = ""
    nature: str = ""
    moves: str = ""  # gescheiden door " / "

    def to_showdown(self):
        """Geeft de Pokémon terug in het tekstformaat van Showdown."""
        first = self.species
        if self.item:
            first += f" @ {self.item}"
        lines = [first]
        if self.ability:
            lines.append(f"Ability: {self.ability}")
        if self.tera_type:
            lines.append(f"Tera Type: {self.tera_type}")
        if self.evs:
            lines.append(f"EVs: {self.evs}")
        if self.nature:
            lines.append(f"{self.nature} Nature")
        for move in self.moves.split(" / "):
            if move:
                lines.append(f"- {move}")
        return "\n".join(lines)
