# Astro

Astro rendert standaard statische HTML zonder JavaScript, en is daardoor de sterkste standaardkeuze voor contentsites, marketingsites en blogs. Problemen ontstaan vooral als islands te veel van de pagina overnemen.

## Rendering

- Standaard statisch (`output: 'static'`). Gebruik server-output of hybride rendering alleen voor routes die het echt nodig hebben.
- Islands: `client:load`, `client:visible`, `client:idle`. Content die in een React- of Vue-island met `client:only` staat, zit niet in de HTML. Gebruik `client:only` nooit voor inhoudelijke content.
- Content in contentcollections (`src/content/`) met een schema, zodat elke entry verplicht title, description en eventueel datum en auteur heeft.

## Metadata

Eén `BaseHead.astro`-component in de layout die props ontvangt:
```astro
---
const { title, description, image, canonical = new URL(Astro.url.pathname, Astro.site) } = Astro.props;
---
<title>{title}</title>
<meta name="description" content={description} />
<link rel="canonical" href={canonical} />
<meta property="og:title" content={title} />
<meta property="og:description" content={description} />
<meta property="og:url" content={canonical} />
{image && <meta property="og:image" content={new URL(image, Astro.site)} />}
```
Stel `site` in `astro.config.mjs` in op het productiedomein, anders kloppen canonicals en sitemap niet.

## Sitemap en robots

- `@astrojs/sitemap` genereert de sitemap op basis van alle routes. Filter drafts en noindex-pagina's uit met de `filter`-optie.
- `robots.txt` in `public/` of als endpoint (`src/pages/robots.txt.ts`) als het per omgeving moet verschillen.

## 404

`src/pages/404.astro`. De meeste hosts serveren die met status 404 bij statische output; controleer met `crawl_check.py`.

## i18n

Ingebouwde i18n-routing (`i18n` in de config) met prefixen per taal. Voeg hreflang toe in `BaseHead` op basis van de beschikbare vertalingen van de huidige pagina.

## Performance

- `astro:assets` met `<Image />` en `<Picture />` voor geoptimaliseerde afbeeldingen.
- Minimaal aantal islands; controleer of interactieve componenten echt client-JS nodig hebben.
