# Pokémon Teams

Command line applicatie om Pokémon Showdown-teams te bewaren.

## Functionaliteiten
- Teams tonen, aanmaken en verwijderen
- Pokémon toevoegen, aanpassen en verwijderen (maximaal 6 per team)
- Teams importeren uit Showdown en in Showdown-formaat tonen
- Zoeken in welk team een Pokémon zit
- CSV-rapport van alle teams

Niet bewaard bij import: bijnaam, geslacht, level, shiny en IVs.

## Installatie
    git clone https://github.com/ThomasVXD/Pokemon-project-python
    cd Pokemon-project-python
    python -m venv .venv
    .venv\Scripts\activate.ps1      (Linux/Mac: source .venv/bin/activate)
    pip install -r requirements.txt

## Instellingen
Kopieer `.env.example` naar `.env`:

    copy .env.example .env      (Linux/Mac: cp .env.example .env)

In `.env` staat de locatie van de SQLite-database:

    DATABASE_PATH=teams.db

Met `teams.db` begin je met een lege database voor je eigen teams. De tabellen
worden bij de start automatisch aangemaakt. Wil je de voorbeeldteams bekijken,
gebruik dan:

    DATABASE_PATH=voorbeeld.db

## Starten
    python main.py

## Gebruik
Kies een nummer in het menu en druk op Enter. Met `0` stop je.

Een team importeren:
1. Kies optie `4` en geef een naam en format (bv. `gen9ou`).
2. Plak de tekst van je team uit Showdown. (https://pokemonshowdown.com/)
3. Druk op Enter, typ `einde` en druk opnieuw op Enter.

Met optie `2` en het id van je team zie je het terug in Showdown-formaat.
Bij optie `6` druk je op Enter om een waarde te behouden.

## Database
- `teams`: id, name, format
- `pokemon`: id, team_id (verwijst naar teams.id), species, item, ability,
  tera_type, evs, nature, moves
