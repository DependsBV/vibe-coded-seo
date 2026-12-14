# Publisher en content

Nieuwssites, magazines, blogs, kennisplatformen, contentgedreven merksites.

## Prioriteiten

1. Artikels volledig in ruwe HTML, met auteur en datums
2. Taxonomie (categorieën, tags) zonder duplicaten en dunne pagina's
3. Interne linking tussen artikels en naar hubpagina's
4. Performance ondanks advertenties en embeds
5. Actualiteit en onderhoud van oudere content

## Artikels

- Beschrijvende H1, intro die de kernvraag beantwoordt.
- Zichtbare auteur met link naar auteurspagina.
- Zichtbare publicatie- en updatedatum. Pas `dateModified` alleen aan bij een inhoudelijke update, niet bij elke build.
- Bronvermelding bij cijfers en citaten.
- Inhoudstafel bij lange artikels, met ankers.

## Taxonomie

- Categoriepagina's als hubs met eigen intro, niet alleen een lijst.
- Tags met minder dan een handvol artikels: noindex of samenvoegen.
- Geen dubbele paden naar hetzelfde artikel (`/blog/slug` en `/categorie/slug`). Eén canonieke URL.
- Crawlbare paginering op archiefpagina's.

## Auteurspagina's

Naam, foto, functie, expertise, links naar profielen, lijst van artikels. Belangrijk voor E-E-A-T, zeker bij YMYL-onderwerpen.

## Feeds en sitemaps

- RSS- of Atom-feed.
- Sitemap per contenttype; een news-sitemap voor nieuwsuitgevers die in Google News willen verschijnen (alleen artikels van de laatste twee dagen).

## Structured data

| Pagina | Schema | Rich result in Google |
|---|---|---|
| Artikel | `Article`, `NewsArticle` of `BlogPosting` met headline, image, datePublished, dateModified, author (`Person` met url) en publisher | Ja, verbeterde weergave in Top Stories en Discover-context |
| Auteur | `Person` (of `ProfilePage`) | Context |
| Categorie | `BreadcrumbList`, `CollectionPage` | Breadcrumbs |
| FAQ-blok | `FAQPage` | Sterk beperkt; vooral context |

Gebruik `assets/schema/article.json`.

## Typische fouten

- Blogcontent client-side geladen uit een headless CMS of Supabase.
- Markdown die pas in de browser naar HTML wordt omgezet.
- Alle artikels met dezelfde builddatum als `dateModified`.
- Afbeeldingen zonder afmetingen, waardoor CLS.
- Infinite scroll op het archief zonder gepagineerde URL's.

## GEO

- Begin elk artikel met een direct antwoord.
- Eigen data, onderzoek en citaten van experts verhogen de kans op citatie.
- Houd evergreen-artikels actueel en toon dat met een updatedatum en een korte wijzigingsnotitie.
