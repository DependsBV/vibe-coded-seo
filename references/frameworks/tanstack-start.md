# TanStack Start

Full-stack React-framework met SSR, SSG en CSR per route. Nieuwe Lovable-projecten draaien erop. De API is de voorbije versies meermaals gewijzigd: controleer de versie in package.json en de actuele TanStack-documentatie voor je code schrijft.

## Rendering

- SSR is standaard. Controleer of routes niet expliciet op client-only (`ssr: false`) staan, behalve waar dat bewust is (dashboards, accountpagina's).
- Data ophalen in de `loader` van de route, niet in `useEffect`. Alleen data uit de loader zit in de server-gerenderde HTML.
- Statische pre-rendering is mogelijk via de prerender-optie in de Vite-plugin van TanStack Start, met link-crawling om alle routes te vinden. Interessant voor contentpagina's die weinig wijzigen.

## Metadata per route

```ts
export const Route = createFileRoute('/diensten/$slug')({
  loader: ({ params }) => getService(params.slug),
  head: ({ loaderData }) => ({
    meta: [
      { title: `${loaderData.title} | Merk` },
      { name: 'description', content: loaderData.description },
      { property: 'og:title', content: loaderData.title },
    ],
    links: [{ rel: 'canonical', href: `https://www.voorbeeld.be/diensten/${loaderData.slug}` }],
    scripts: [{ type: 'application/ld+json', children: JSON.stringify(serviceJsonLd(loaderData)) }],
  }),
  component: ServicePage,
});
```

De root-route moet `<HeadContent />` in de `<head>` renderen, anders komen de tags niet in de HTML. Controleer dat als eerste wanneer meta ontbreekt.

## 404

Gooi `notFound()` in de loader als een item niet bestaat en definieer een `notFoundComponent`. Controleer met `crawl_check.py` dat de serverstatus effectief 404 is.

## Sitemap en robots

Maak server-routes die `sitemap.xml` en `robots.txt` genereren op basis van de routes en de database. De syntax voor server-routes verschilt per versie; volg de documentatie van de geïnstalleerde versie.

## Links

Gebruik `<Link to="...">` van TanStack Router; die rendert een `<a href>`. Vervang `navigate()` op knoppen door links waar het om navigatie gaat.
