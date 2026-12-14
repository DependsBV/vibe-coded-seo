# Lovable

**Laatst geverifieerd:** december 2026. Controleer de Lovable-documentatie (docs.lovable.dev, sectie SEO) als deze datum ouder is dan drie maanden.

## Stack en rendering

Lovable heeft twee generaties projecten, en de aanpak verschilt volledig:

| Generatie | Herkenning | Rendering |
|---|---|---|
| Nieuw (aangemaakt vanaf 13 mei 2026) | TanStack Start, `@tanstack/react-start` in package.json, `app.config.ts` of routes met `createFileRoute` | Server-side rendering |
| Oud | Vite + React Router, `vite.config.ts`, `src/main.tsx`, `index.html` met `<div id="root">`, vaak `lovable-tagger` als devDependency | Client-side, met door Lovable gegenereerde pre-rendered snapshots voor crawlers |

Oude projecten kunnen naar TanStack Start migreren via de projectinstellingen (optie "Migrate" als die beschikbaar is). Dat is de aanbevolen route voor SEO-kritische sites, maar het is een ingreep: laat de gebruiker eerst een backup of GitHub-sync maken en test daarna alle routes, formulieren en Supabase-koppelingen.

Draai de rendering-gate in elk geval. Pre-rendering kan per route mislukken, bijvoorbeeld bij pagina's die data van Supabase ophalen na het laden.

## Ingebouwde hulpmiddelen

Lovable heeft een SEO- en AI-zoekreview in het product en een koppeling met Search Console en Semrush-data. Gebruik die als aanvulling, niet als vervanging van deze audit: ze controleren niet alles uit de checklist.

## Typische problemen

- Eén title en description in `index.html` voor alle routes (oude stack).
- Meta via `react-helmet` of `useEffect`: werkt alleen als de pre-rendering die meeneemt. Controleer in de ruwe HTML.
- Publicatie op `*.lovable.app` naast het eigen domein: controleer of het eigen domein als primair is ingesteld en of de lovable.app-versie redirect of een canonical naar het eigen domein heeft.
- Blog- of productcontent uit Supabase die client-side geladen wordt.
- Geen sitemap, of een statische `public/sitemap.xml` die niet meegroeit.
- Navigatie via `navigate()` op knoppen in plaats van `<Link>`.
- Grote bundles door volledige iconen- en animatiebibliotheken.

## Prompt-modus: voorbeeldprompts

Eén wijziging per prompt. Pas routes en namen aan de site aan.

**Meta per route (TanStack Start):**
```
Voeg aan elke route een head()-functie toe met een unieke title, meta description, canonical (absolute URL op [domein]) en Open Graph-tags. Gebruik deze waarden: [lijst per route]. Wijzig niets aan layout of styling. Toon daarna per route de gegenereerde head-tags.
```

**Echte links:**
```
Zoek alle knoppen en elementen die navigeren met navigate() of window.location en vervang ze door <Link to="..."> zodat ze als <a href> renderen. Behoud de huidige styling. Geef een lijst van de gewijzigde bestanden.
```

**Sitemap:**
```
Genereer /sitemap.xml dynamisch op basis van alle publieke routes en alle gepubliceerde [blogposts/producten] uit de database. Alleen canonieke URL's op [domein]. Voeg in /robots.txt een regel Sitemap: https://[domein]/sitemap.xml toe.
```

**404:**
```
Zorg dat onbestaande URL's een echte HTTP-status 404 teruggeven in plaats van 200, met de bestaande NotFound-pagina als inhoud.
```

Na elke prompt: de gebruiker publiceert opnieuw, daarna draai je `render_diff.py` of `crawl_check.py` op het eigen domein.
