# Next.js (App Router)

Next.js rendert standaard op de server. De meeste problemen ontstaan doordat code onnodig client-side wordt gemaakt. Controleer de Next.js-versie in package.json; de API's hieronder gelden voor recente versies van de App Router. Bij de Pages Router (`pages/`-map) gebruik je `next/head` en `getStaticProps` of `getServerSideProps`.

## Rendering

- `page.tsx` en `layout.tsx` moeten servercomponenten blijven. Verplaats `'use client'` naar kleine interactieve componenten.
- Data ophalen in de servercomponent (`async function Page()`), niet in `useEffect`.
- Statische generatie voor contentpagina's: `generateStaticParams` voor dynamische routes, en `export const revalidate = 3600` (of on-demand revalidatie) voor content die verandert.

## Metadata

In de root-layout:
```ts
export const metadata: Metadata = {
  metadataBase: new URL('https://www.voorbeeld.be'),
  title: { default: 'Merk', template: '%s | Merk' },
  description: '...',
  openGraph: { siteName: 'Merk', locale: 'nl_BE', type: 'website' },
};
```

Per route:
```ts
export async function generateMetadata({ params }): Promise<Metadata> {
  const item = await getItem((await params).slug);
  return {
    title: item.seoTitle,
    description: item.seoDescription,
    alternates: {
      canonical: `/producten/${item.slug}`,
      languages: { 'nl-BE': `/nl/...`, 'fr-BE': `/fr/...` },
    },
    openGraph: { images: [item.image] },
  };
}
```

`metadataBase` zorgt dat relatieve canonicals absoluut worden. Zonder `metadataBase` krijg je in sommige gevallen localhost- of vercel.app-URL's.

## 404

Roep `notFound()` aan uit `next/navigation` als een item niet bestaat. Dat geeft een echte 404 met `not-found.tsx`. Een component die zelf "niet gevonden" toont zonder `notFound()` geeft een 200.

## Sitemap en robots

`app/sitemap.ts`:
```ts
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const items = await getAllPublishedItems();
  return [
    { url: 'https://www.voorbeeld.be/', lastModified: new Date() },
    ...items.map(i => ({ url: `https://www.voorbeeld.be/producten/${i.slug}`, lastModified: i.updatedAt })),
  ];
}
```
Bij grote sites: `generateSitemaps` om op te splitsen.

`app/robots.ts` met verwijzing naar de sitemap. Zet op niet-productieomgevingen een disallow of noindex op basis van een omgevingsvariabele, zodat preview-deploys niet geïndexeerd worden.

## Structured data

JSON-LD rechtstreeks in de servercomponent:
```tsx
<script
  type="application/ld+json"
  dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c') }}
/>
```
De `replace` voorkomt dat content met `</script>` de pagina breekt.

## Performance

- `next/image` met `priority` op de LCP-afbeelding en `sizes` op responsieve afbeeldingen.
- `next/font` voor zelf gehoste fonts zonder layout shift.
- `next/dynamic` voor zware client-componenten onder de vouw.
- Controleer bundlegrootte met `@next/bundle-analyzer`.

## Redirects en hosts

Redirects in `next.config` (`redirects()`) of middleware. Forceer het canonieke host-formaat (www of non-www) in middleware of in de hostinginstellingen.
