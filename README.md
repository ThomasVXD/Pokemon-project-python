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
    .venv\Scripts\activate.bat      (Linux/Mac: source .venv/bin/activate)
    pip install -r requirements.txt

## Instellingen
Kopieer `.env.example` naar `.env`:

    DATABASE_PATH=teams.db

`DATABASE_PATH` is de locatie van de SQLite-database. De tabellen worden bij
de start automatisch aangemaakt. Voorbeelddata: gebruik
`DATABASE_PATH=voorbeeld.db`.

## Starten
    python main.py

## Database
- `teams`: id, name, format
- `pokemon`: id, team_id (verwijst naar teams.id), species, item, ability,
  tera_type, evs, nature, moves
