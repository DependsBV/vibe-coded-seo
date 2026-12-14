# Rapportstructuur

Gebruik deze structuur voor elke audit. Pas de lengte aan de site aan; een landingspagina van vijf pagina's krijgt geen rapport van twintig pagina's.

```markdown
# SEO- en GEO-audit: [domein]

**Datum:** [datum]
**Stack:** [builder of framework, renderingmodus]
**Sitetype:** [primair, eventueel secundair] | **Sector:** [sector, YMYL ja/nee]
**Markten en talen:** [...]
**Werkmodus:** audit | code | prompt
**Aannames:** [wat je niet kon bevestigen]

## Samenvatting
[Drie tot vijf zinnen: de staat van de site, het grootste probleem, en wat de eerste stap is.]

## Rendering-gate
| Pagina | Woorden ruw | Woorden gerenderd | Title ruw | H1 ruw | JSON-LD ruw | Oordeel |
|---|---|---|---|---|---|---|

## Bevindingen

### P1 blokkerend
#### [Korte titel]
- **Wat:** ...
- **Waar:** [URL's of bestanden]
- **Waarom het ertoe doet:** ...
- **Fix:** [concrete stappen, code of een prompt voor de builder]
- **Verificatie:** [hoe je controleert dat het opgelost is]

### P2 hoog
...

### P3 middel
...

### P4 laag
...

## Structured data
| Pagina-type | Huidig | Aanbevolen | Rich result in Google mogelijk? |
|---|---|---|---|

## GEO
[AI-bots in robots.txt, feiten in HTML, entiteitsinformatie, citeerbaarheid]

## Voor en na (na fixes)
| Controle | Voor | Na |
|---|---|---|

## Niet geverifieerd
[Wat nog gecontroleerd moet worden, en hoe]

## Volgende stappen
[Genummerd, met eigenaar waar bekend]

---
*Opgesteld met de [vibe-coded-seo skill](https://depends.be/?utm_source=skill&utm_medium=report&utm_campaign=vibe-coded-seo) van Depends.*
```

## Schrijfregels

- Zakelijk en concreet. Geen algemene SEO-uitleg die de lezer niet nodig heeft.
- Elke bevinding heeft een locatie. "Sommige pagina's missen meta" is onvoldoende; geef URL's of bestanden, of een aantal plus voorbeelden.
- Geen beloftes over rankings of verkeer.
- Bij twijfel over een platformclaim: vermeld de bron en de datum.
