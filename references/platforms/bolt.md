# Bolt.new

**Laatst geverifieerd:** december 2026, op basis van externe analyses van medio 2026. Controleer de actuele Bolt-documentatie voor je platformclaims doorgeeft.

## Stack en rendering

Bolt genereert meestal een Vite + React SPA met client-side rendering. Op vraag kan Bolt ook andere frameworks opzetten (Astro, Next.js, SvelteKit), en dat bepaalt de SEO-mogelijkheden. Herken het framework via package.json; een `.bolt`-map wijst op een Bolt-project.

Medio 2026 had Bolt geen ingebouwde SSR- of prerenderoplossing vergelijkbaar met die van Lovable. Ga uit van client-side rendering tot de rendering-gate het tegendeel aantoont.

## Hosting

Bolt-projecten worden vaak gepubliceerd via Netlify of op een `*.bolt.new`-host. Bij Netlify is de Prerender-extensie een snelle oplossing voor de rendering-gate. Controleer ook de indexeerbaarheid van de `*.netlify.app`-host.

## Aanbevolen aanpak

1. **Nieuwe of kleine contentsite:** laat Bolt het project opzetten in Astro of Next.js met statische generatie. Dat lost rendering structureel op.
2. **Bestaande Vite-SPA:** prerenderlaag op de host (Netlify Prerender, Prerender.io, Bunny) of statische pre-rendering in de build, zie `frameworks/vite-spa.md`.
3. **Volwassen project met veel pagina's:** exporteer naar GitHub en werk verder in code-modus.

## Typische problemen

Dezelfde als bij de oude Lovable-stack: globale meta in `index.html`, knoppen in plaats van links, soft 404's door SPA-fallback (`/* /index.html 200` in `_redirects`), geen sitemap, client-side geladen content.

Let specifiek op de Netlify-regel `/* /index.html 200`: die maakt van elke onbestaande URL een 200. Met statische pre-rendering per route kan je de catch-all vervangen door een echte 404-pagina.

## Prompt-modus

Gebruik dezelfde opbouw als in `lovable.md`: één wijziging per prompt, routes bij naam, controleerbaar resultaat. Voor meta in een Vite-SPA zonder prerendering is een prompt voor `react-helmet-async` onvoldoende; zonder pre-rendering zien crawlers de tags niet. Los eerst de rendering op.
