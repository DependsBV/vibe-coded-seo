# Vite + React SPA (React Router)

De standaardoutput van oudere Lovable-projecten, Bolt en veel snelle prototypes. De server stuurt `index.html` met een lege `<div id="root">`. Alles wat erna komt, hangt af van JavaScript.

## Beslisboom

1. **Is SEO-verkeer belangrijk voor deze site?** Nee (interne tool, app achter login): beperk je tot meta op de landingspagina, noindex op de app, en stop hier.
2. **Hoeveel pagina's, en hoe vaak verandert de content?**
   - Weinig pagina's, weinig wijzigingen: statische pre-rendering in de build.
   - Veel pagina's of content uit een database: prerenderlaag op de host, of migratie.
3. **Code-toegang en tijd voor een migratie?** Voor een contentsite die moet groeien, is migratie naar Astro (contentsite), Next.js of TanStack Start (meer app-logica) de structurele oplossing. Stel het voor met de afweging, voer het niet uit zonder bevestiging.

## Optie A: statische pre-rendering in de build

Genereert per route een HTML-bestand met de gerenderde content. Mogelijke tools: `vite-react-ssg`, of een eigen script dat de build met Playwright per route rendert en wegschrijft. Controleer of de gekozen library nog onderhouden wordt en compatibel is met de React- en React Router-versie; `react-snap` wordt bijvoorbeeld niet meer onderhouden.

Aandachtspunten:
- Elke route moet bekend zijn bij de build (lijst van slugs uit de database of het CMS).
- Data die in de browser opgehaald wordt, moet tijdens de pre-render beschikbaar zijn, anders staat er een spinner in de HTML.
- Na pre-rendering: vervang de catch-all fallback (`/* /index.html 200`) door een echte 404-pagina.

## Optie B: prerenderlaag op de host

Een dienst die voor bots een gerenderde versie serveert (Prerender.io, Netlify Prerender, Bunny Optimizer, DNS-oplossingen voor builders). Snel en zonder codewijziging. Nadelen: extra kost, cache die achterloopt op wijzigingen, en het lost performance voor gebruikers niet op. Controleer na installatie met `render_diff.py` met verschillende user-agents (`--ua googlebot`, `--ua gptbot`).

## Meta

Gebruik `react-helmet-async` of de ingebouwde `<title>`- en `<meta>`-ondersteuning van React 19 per pagina. Dit heeft alleen effect voor crawlers als optie A of B actief is. Zonder pre-rendering zien AI-bots alleen wat in `index.html` staat; zet daar minstens een goede title, description en Organization-schema voor de homepage.

## Overige punten

- `BrowserRouter`, nooit `HashRouter`.
- `<Link>` voor navigatie.
- Sitemap genereren in een build-script op basis van de routes en de content.
- Code-splitting per route met `lazy()` om de initiële bundle klein te houden.
