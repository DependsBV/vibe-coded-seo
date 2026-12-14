# SEO- en GEO-regels voor dit project

<!-- Template uit de vibe-coded-seo skill van Depends (depends.be). Vul de [velden] in en verwijder wat niet van toepassing is. -->

## Projectcontext
- Productiedomein: [https://www.voorbeeld.be]
- Sitetype: [bv. B2B-dienstverlener met blog]
- Talen en markten: [nl-BE, fr-BE]
- Doel: [leads / verkoop / bereik / lokale bezoeken]

## Rendering
- Alle inhoudelijke pagina's renderen op de server of statisch. Hoofdcontent, title, meta, canonical, H1, interne links en JSON-LD staan in de HTML die de server terugstuurt, zonder JavaScript.
- Haal paginadata op in de server-loader of servercomponent, niet in `useEffect` of een client-fetch.
- Client-side rendering alleen voor interactieve onderdelen (formulieren, filters, carousels) en voor pagina's achter login.

## Elke pagina
- Unieke title en meta description, ingevuld via de centrale SEO-helper. Geen pagina zonder beide.
- Eén beschrijvende H1, logische koppenvolgorde.
- Self-referencing canonical, absoluut, op het productiedomein.
- Open Graph-tags (title, description, image, url).
- Bij meertaligheid: hreflang naar alle taalversies, vertaalde slug en meta, taalprefix in de URL.

## Links en routing
- Navigatie altijd met echte links (`<a href>` of de Link-component van het framework). Geen `onClick` met `navigate()` voor navigatie.
- Geen hash-routing.
- Onbestaande URL's geven HTTP-status 404, niet 200.
- Verplaatste pagina's krijgen een 301-redirect.

## Sitemap en robots
- Sitemap wordt automatisch gegenereerd uit routes en content, met alleen indexeerbare, canonieke URL's.
- robots.txt verwijst naar de sitemap. Niet-productieomgevingen zijn noindex.
- Blokkeer nooit JS- of CSS-bestanden.

## Structured data
- JSON-LD server-side, alleen voor wat zichtbaar op de pagina staat. Geen verzonnen reviews, ratings, prijzen of adressen.
- Organization en WebSite in de root-layout; BreadcrumbList op diepere pagina's.
- Per paginatype: [bv. Service op dienstpagina's, Article op blogposts, Product op productpagina's].

## Afbeeldingen en performance
- Alt-tekst op inhoudelijke afbeeldingen, width en height of aspect-ratio, WebP of AVIF.
- LCP-afbeelding niet lazy loaden.
- Geen volledige iconen- of animatiebibliotheken importeren voor een handvol elementen.

## GEO
- Kernfeiten (prijzen of prijsrange, adres, uren, specificaties, voorwaarden) als tekst in de HTML, niet alleen in afbeeldingen of widgets.
- Begin inhoudelijke pagina's met een direct antwoord op de kernvraag.

## Bij elke nieuwe pagina of route
Controleer en meld: title, description, H1, canonical, server-gerenderde content, echte links ernaartoe, opgenomen in sitemap, juist schema, afbeeldingen met alt.
