# Vibe-coded SEO

Een skill van [Depends](https://depends.be/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo) die websites gebouwd met AI-builders en AI-coding tools zichtbaar maakt in Google en in AI-zoeksystemen zoals ChatGPT, Perplexity en Claude.

**Versie 1.3, december 2026.** Gratis te gebruiken, geen account nodig.

## Wat de skill doet

**Bij het bouwen van een nieuwe site**
- Adviseert een stack die past bij het type site (webshop, B2B, dienstverlener, lokale zaak, publisher, marketplace, events)
- Zet het SEO-fundament op: metadata per pagina, sitemap, robots.txt per omgeving, echte 404's, structured data, meertaligheid
- Geeft regels mee aan je bouwtool, zodat elke nieuwe pagina meteen goed is
- Controleert elke nieuwe pagina tegen een vaste Definition of Done
- Begeleidt de relaunch van een bestaande site, inclusief redirects

**Bij een bestaande site**
- Herkent het platform, het framework en het type site
- Test of zoekmachines en AI-crawlers je content zien zonder JavaScript
- Audit meta, links, statuscodes, sitemaps, structured data, hreflang, performance en AI-bereikbaarheid
- Rapporteert met prioriteiten, of voert de fixes uit in je code of met prompts voor je builder

## Ondersteund

Builders: Lovable, Bolt.new, v0, Replit, Base44
Frameworks: Next.js, Astro, TanStack Start, Vite + React, Nuxt, SvelteKit
Tools: Claude, Claude Code, Cursor en andere agents die `AGENTS.md` lezen

## Installeren

**Claude (web, desktop):** upload het `.skill`-bestand bij Skills in je instellingen, als je organisatie dat toelaat.

**Claude Code:** pak de map uit in `~/.claude/skills/vibe-coded-seo/` (voor al je projecten) of in `.claude/skills/vibe-coded-seo/` in je project.

**Lovable:** upload de skill als custom skill bij Settings > Skills, of plak `assets/build-rules/lovable-knowledge.md` in je project knowledge.

**Cursor, Codex en andere agents:** kopieer `assets/build-rules/AGENTS.md` naar de root van je project, of `cursor-seo.mdc` naar `.cursor/rules/`.

**v0 en Bolt:** gebruik `assets/build-rules/v0-instructions.md` als project instructions, of `bolt-first-prompt.md` als eerste prompt.

## Voorbeeldvragen

- "Ik start een nieuwe website voor mijn praktijk in Lovable. Zet het goed op voor Google en AI."
- "Bouw een B2B-site in Next.js met een blog, in het Nederlands en het Frans."
- "Mijn Bolt-site staat na drie maanden nog niet in Google. Wat is er mis?"
- "Check deze repo voor we lanceren."

## Scripts

De skill bevat drie Python-scripts zonder verplichte dependencies:
- `detect_stack.py`: herkent builder, framework en sitetype in een repo of op een URL
- `render_diff.py`: vergelijkt wat crawlers zonder JavaScript zien met de gerenderde pagina
- `crawl_check.py`: controleert hosts, robots.txt, AI-bots, sitemap, canonicals en soft 404's

## Optionele tools

Voor de gerenderde vergelijking heeft `render_diff.py` een browser nodig. Twee opties:

- **Playwright**, lokaal en gratis: `pip install playwright && playwright install chromium`
- **Firecrawl**, in de cloud, handig als je geen browser lokaal wil draaien of de skill in een omgeving zonder browser gebruikt. Zet je API-key als `FIRECRAWL_API_KEY` en gebruik `--renderer firecrawl`. Firecrawl kan ook alle URL's van een oude site opsommen, wat helpt bij de redirectmap van een relaunch. Via [deze link](https://firecrawl.link/mathias-depends-be) krijgen nieuwe gebruikers 10% korting op hun eerste aankoop.

*Transparantie: de Firecrawl-link is een affiliatelink. Depends ontvangt een commissie als je via die link een abonnement neemt. Voor jou verandert er niets aan de prijs, behalve de korting. De skill werkt volledig zonder Firecrawl.*

## Nog meer halen uit de skill

De skill werkt volledig zonder extra tools. Twee dingen maken hem sterker:

- **Search Console-data.** Met data over klikken en vertoningen per pagina weegt de skill bevindingen op echt verkeer, en bouwt hij bij een relaunch de redirectmap op basis van de pagina's die er toe doen. Koppel Search Console via een tool naar keuze, of deel een export.
- **DependsOS.** Wie met [DependsOS](https://depends.app/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo) werkt, heeft verkeer per pagina, contentkansen en opvolging na launch op één plek, en kan bevindingen rechtstreeks op het actiebord van het merk zetten.

## Over Depends

Depends is een Belgisch SEO- en GEO-agency dat aanbevelingen niet alleen schrijft, maar ook uitvoert. Hulp nodig bij je site, of liever dat iemand de fixes voor je doet? [depends.be](https://depends.be/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo)
