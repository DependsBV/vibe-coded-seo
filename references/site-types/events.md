# Events

Beurzen, congressen, festivals, concerten, workshops, webinars.

## Prioriteiten

1. Event-schema met correcte status en datums
2. Duidelijke strategie voor URL's van terugkerende edities
3. Praktische informatie als tekst
4. Programma, sprekers en exposanten als crawlbare pagina's

## Terugkerende edities

Kies één van twee modellen en houd het consequent:
- **Evergreen-URL** (`/beurs-naam`) die elk jaar geüpdatet wordt, met archiefpagina's per editie (`/beurs-naam/2026`). Bouwt autoriteit op over de jaren. Meestal de beste keuze.
- **URL per editie**, met een redirect of duidelijke link van de vorige naar de nieuwe editie.

Laat oude edities nooit zonder link naar de nieuwe staan.

## Praktische informatie

Datum, uren, locatie met adres, bereikbaarheid, prijzen en tickets, doelgroep. Als tekst, niet enkel in een afbeelding of pdf.

## Programma, sprekers, exposanten

Eigen pagina per spreker of exposant als dat zinvol is (zoekvraag op namen, linkwaarde). Lijsten crawlbaar, niet uitsluitend via een client-side app van een ticketing- of eventplatform.

## Structured data

| Pagina | Schema | Rich result in Google |
|---|---|---|
| Event | `Event` (of subtype zoals `BusinessEvent`, `MusicEvent`, `ExhibitionEvent`) met name, startDate, endDate, eventStatus, eventAttendanceMode, location (`Place` met adres of `VirtualLocation`), offers, organizer, performer | Ja, eventresultaten |
| Organisator | `Organization` | Context |

Bij uitstel of annulering: `eventStatus` aanpassen (`EventPostponed`, `EventCancelled`, `EventRescheduled`) en `previousStartDate` invullen. Gebruik `assets/schema/event.json`.

## Typische fouten

- Event-schema met datums van vorig jaar.
- Programma via een iframe of widget van een extern platform.
- Elke editie op een nieuw domein of subdomein zonder redirects.
- Ticketprijzen alleen zichtbaar na doorklikken naar het ticketplatform.

## GEO

Vragen als "welke beurzen over [thema] in [land] in [jaar]" worden door AI-systemen beantwoord op basis van eventpagina's en eventoverzichten. Zorg dat datum, locatie, thema en doelgroep in de eerste alinea staan, en dat de event op relevante externe agenda's vermeld staat.
