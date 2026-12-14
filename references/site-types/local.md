# Lokale business

Winkels, horeca, praktijken, salons, garages, kantoren met één of meerdere vestigingen.

## Prioriteiten

1. NAP (naam, adres, telefoon) consistent en als tekst op de site
2. Eén pagina per vestiging bij meerdere locaties
3. LocalBusiness-schema met het juiste subtype
4. Afstemming met Google Business Profile

## Vestigingspagina's

Per vestiging een eigen URL met:
- volledige NAP als tekst
- openingsuren, inclusief afwijkende uren (feestdagen)
- kaart (embed is prima, maar het adres moet ook als tekst staan)
- unieke content: team, specifieke diensten, bereikbaarheid, parkeren, lokale info
- link naar het Google Business Profile en reviews

Geen kopieën met alleen een andere plaatsnaam; dat geeft dunne content.

Een overzichtspagina met alle vestigingen, crawlbaar gelinkt (geen kaart die alleen via JS werkt).

## Structured data

Gebruik het specifiekste subtype dat past (`Restaurant`, `Dentist`, `AutoRepair`, `RealEstateAgent`, `Store`, ...). Per vestigingspagina een eigen `LocalBusiness` met `address`, `geo`, `openingHoursSpecification`, `telephone`, `url`, en `parentOrganization` naar de hoofdorganisatie.

Gebruik `assets/schema/local-business.json`.

| Schema | Rich result in Google |
|---|---|
| `LocalBusiness` | Ondersteunt lokale context; het Google Business Profile is bepalender voor de lokale resultaten |
| `Restaurant` met `menu`, `servesCuisine`, `acceptsReservations` | Context |

## Typische fouten

- Adres en uren alleen in een kaartwidget of afbeelding.
- Openingsuren hardcoded op meerdere plaatsen die niet overeenkomen.
- Vestigingen alleen via een zoekfunctie of kaart bereikbaar.
- Telefoonnummer niet klikbaar (`tel:`) op mobiel.

## GEO

AI-systemen beantwoorden "waar kan ik [dienst] in [plaats]". Ze combineren de site met Google Business Profile, reviewplatformen en directories. Zorg voor consistente gegevens overal, en voor tekst die beschrijft wat de zaak onderscheidt (specialisaties, prijsniveau, voor wie).
