# E-commerce

## Prioriteiten

1. Product- en categoriepagina's volledig in ruwe HTML (naam, prijs, voorraad, beschrijving, specificaties)
2. Facetnavigatie en parameters onder controle
3. Categoriepagina's als sterkste landingspagina's
4. Product-schema met correcte Offer-gegevens
5. Afhandeling van uitverkochte en verwijderde producten

## Facetten en filters

Het grootste risico bij webshops op schaal. Elke combinatie van filters (kleur, maat, prijs, merk, sortering) kan een eigen URL opleveren. Gevolg: duizenden dunne of dubbele URL's die crawlbudget verspillen.

Bepaal per facet:
- **Indexeerbaar** als er zoekvolume op de combinatie zit ("zwarte sneakers", "Nike hardloopschoenen"): eigen statische URL, eigen title, H1 en tekst, opgenomen in de sitemap.
- **Niet indexeerbaar** voor de rest: geen crawlbare links (filters als formulier of knop zonder href), of canonical naar de basiscategorie, of noindex. Sortering en paginagrootte nooit indexeerbaar.

In vibe-coded shops staan filters vaak in state zonder URL (dan is er geen indexatieprobleem, maar ook geen kans op longtail), of in query-parameters die allemaal crawlbaar zijn. Beide komen voor; kies bewust.

## Categoriepagina's

- Eigen intro- of uitlegtekst, niet alleen een productgrid. Zet de kern bovenaan, uitgebreidere uitleg en FAQ onder de producten.
- Crawlbare paginering (`?page=2` met echte links), geen infinite scroll zonder fallback.
- Interne links naar subcategorieën en populaire filters.

## Productpagina's

- Unieke beschrijving, niet de leverancierstekst die ook bij concurrenten staat.
- Specificaties als HTML-tabel of lijst, niet enkel in afbeeldingen of tabs die client-side laden.
- Varianten: één URL per product met varianten als optie, of aparte URL's per variant met canonical naar het hoofdproduct. Kies op basis van zoekgedrag.
- Reviews server-side gerenderd als ze er zijn.

## Uitverkocht en verwijderd

- Tijdelijk uitverkocht: pagina blijft 200, `availability` op OutOfStock, alternatieven tonen.
- Definitief weg: 301 naar opvolger of meest relevante categorie; 410 als er niets relevants is.
- Nooit massaal naar de homepage redirecten.

## Structured data

| Pagina | Schema | Rich result in Google |
|---|---|---|
| Product | `Product` met `Offer` (price, priceCurrency, availability, url), `brand`, `sku`/`gtin`, `image`, eventueel `aggregateRating` en `review` | Ja: productsnippets en merchant listings. Voor merchant listings ook verzend- en retourinformatie (`shippingDetails`, `hasMerchantReturnPolicy`) |
| Categorie | `BreadcrumbList`, eventueel `ItemList` | Breadcrumbs |
| Homepage | `Organization` met retourbeleid op organisatieniveau, `WebSite` | Kennispaneel-context |

Gebruik `assets/schema/product.json`. Reviews en ratings alleen als ze echt zijn en zichtbaar op de pagina staan.

Koppel waar mogelijk Google Merchant Center; de feed en het schema moeten dezelfde prijs en beschikbaarheid tonen.

## Typische fouten in vibe-coded shops

- Producten en prijzen client-side opgehaald uit Supabase, Shopify Storefront API of Stripe.
- Prijs in schema wijkt af van zichtbare prijs (of staat hardcoded in een template).
- Alle productlinks als `onClick` op een kaart.
- Cart en checkout indexeerbaar.
- Productfoto's als enorme PNG's.

## GEO

- Productfeiten in tekst: afmetingen, materiaal, compatibiliteit, gebruik, voor wie.
- Koopgidsen en vergelijkingen ("welke X voor Y") die naar categorieën linken.
- Duidelijke verzend-, retour- en garantie-informatie in HTML; AI-systemen nemen die mee in aanbevelingen.
