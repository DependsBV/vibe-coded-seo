# Replit en Base44

**Laatst geverifieerd:** december 2026, op basis van externe metingen van eind 2026. Controleer de actuele documentatie voor je platformclaims doorgeeft.

Externe metingen tonen dat sites op Replit en Base44 vaak weinig leesbare tekst teruggeven voordat scripts draaien. Behandel ze dus als client-side tot de rendering-gate het tegendeel bewijst.

## Replit

- **Stack wisselt sterk** per project: Vite + React, Express met een SPA, Next.js, Flask of FastAPI met templates. Lees `.replit`, package.json of requirements.txt en kies daarna het passende frameworkbestand.
- **Hosts:** `*.replit.app` en `*.repl.co`. Koppel een eigen domein en controleer canonicals en redirects.
- **Server aanwezig:** omdat Replit-apps vaak al een Node- of Python-server hebben, is server-side renderen van de belangrijkste pagina's (of templates in Flask/Express) een haalbare route.
- **Deploymenttype:** autoscale-deploys kunnen een koude start hebben die de eerste respons vertraagt. Houd rekening met time-outs van crawlers bij de rendering-gate.

## Base44

- **Gesloten platform** met een eigen SDK (`@base44/sdk`) en hosting. Je hebt beperkte controle over de serverrespons.
- **Werk vooral in prompt-modus**, of via een prerenderlaag op DNS- of CDN-niveau.
- **Geschikt voor apps, minder voor contentsites.** Als SEO-verkeer een hoofddoel is (blog, veel landingspagina's), stel voor om het marketinggedeelte op een aparte, crawlbare stack te zetten (bijvoorbeeld Astro op het hoofddomein) en de Base44-app op een subdomein zoals `app.`.

## Algemeen voor beide

Dezelfde basisproblemen als andere SPA-builders: globale meta, JS-navigatie, soft 404's, ontbrekende sitemap. Zie `checklist.md`.
