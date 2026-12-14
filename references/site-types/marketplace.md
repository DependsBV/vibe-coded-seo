# Marketplace en directory

Vacaturesites, vastgoedplatformen, overzichten van leveranciers of zaken, vergelijkers, platformen met user-generated content.

## Prioriteiten

1. Kwaliteitsdrempel voor indexatie
2. Crawlbudget en interne linking op schaal
3. Landingspagina's op combinaties met zoekvraag (type plus locatie)
4. Afhandeling van verlopen listings

## Kwaliteitsdrempel

Niet elke listing of profielpagina verdient indexatie. Stel regels op, bijvoorbeeld: indexeerbaar als er een beschrijving van minimaal een aantal woorden, een afbeelding en contactgegevens zijn. Lege of bijna lege pagina's krijgen `noindex` tot ze aangevuld zijn. Dat beschermt de kwaliteitsperceptie van de hele site.

## Combinatiepagina's

Pagina's als "[categorie] in [stad]" zijn vaak de belangrijkste landingspagina's. Genereer ze alleen waar er aanbod is (minstens enkele listings) en geef ze een eigen intro. Zonder aanbod: niet genereren of noindex.

## Schaal

- Sitemaps opgesplitst per type, met alleen indexeerbare URL's.
- Hubpagina's (per categorie, per regio) die naar listings linken, zodat elke listing binnen enkele klikken bereikbaar is.
- Zoek- en filterresultaten met willekeurige parameters niet indexeerbaar.
- Server-side rendering is hier niet optioneel; een client-side marketplace is voor zoekmachines grotendeels onzichtbaar.

## Verlopen listings

- Vacature of aanbod verlopen: pagina eventueel kort laten staan met melding en alternatieven, daarna 410 of 301 naar de categorie. Bij JobPosting: `validThrough` correct invullen en de pagina weghalen of het schema verwijderen na afloop.

## Structured data

Afhankelijk van het type listing:

| Type | Schema | Rich result in Google |
|---|---|---|
| Vacatures | `JobPosting` | Ja, Google for Jobs |
| Producten van verkopers | `Product` met `Offer` | Ja |
| Zaken of leveranciers | `LocalBusiness` | Context |
| Evenementen | `Event` | Zie `events.md` |
| Overzichtspagina | `ItemList`, `BreadcrumbList` | Breadcrumbs |

## GEO

AI-systemen gebruiken directories en marketplaces als bron voor aanbevelingen. Gestructureerde, consistente gegevens per listing (categorie, locatie, prijsrange, kenmerken) als tekst verhogen de kans dat het platform als bron wordt gebruikt.
