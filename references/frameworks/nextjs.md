# Next.js (App Router)

Next.js renders on the server by default. Most problems arise because code is made client-side unnecessarily. Check the Next.js version in package.json; the APIs below apply to recent versions of the App Router. With the Pages Router (`pages/` folder), you use `next/head` and `getStaticProps` or `getServerSideProps`.

## Rendering

- `page.tsx` and `layout.tsx` must remain server components. Move `'use client'` to small interactive components.
- Fetch data in the server component (`async function Page()`), not in `useEffect`.
- Static generation for content pages: `generateStaticParams` for dynamic routes, and `export const revalidate = 3600` (or on-demand revalidation) for content that changes.

## Metadata

In the root layout:
```ts
export const metadata: Metadata = {
  metadataBase: new URL('https://www.example.com'),
  title: { default: 'Brand', template: '%s | Brand' },
  description: '...',
  openGraph: { siteName: 'Brand', locale: 'nl_BE', type: 'website' },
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
      canonical: `/products/${item.slug}`,
      languages: { 'nl-BE': `/nl/...`, 'fr-BE': `/fr/...` },
    },
    openGraph: { images: [item.image] },
  };
}
```

`metadataBase` makes relative canonicals absolute. Without `metadataBase`, in some cases you get localhost or vercel.app URLs.

## 404

Call `notFound()` from `next/navigation` when an item does not exist. That returns a real 404 with `not-found.tsx`. A component that shows "not found" itself without `notFound()` returns a 200.

## Sitemap and robots

`app/sitemap.ts`:
```ts
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const items = await getAllPublishedItems();
  return [
    { url: 'https://www.example.com/', lastModified: new Date() },
    ...items.map(i => ({ url: `https://www.example.com/products/${i.slug}`, lastModified: i.updatedAt })),
  ];
}
```
For large sites: `generateSitemaps` to split it up.

`app/robots.ts` with a reference to the sitemap. On non-production environments, set a disallow or noindex based on an environment variable, so that preview deploys are not indexed.

## Structured data

JSON-LD directly in the server component:
```tsx
<script
  type="application/ld+json"
  dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd).replace(/</g, '\\u003c') }}
/>
```
The `replace` prevents content containing `</script>` from breaking the page.

## Performance

- `next/image` with `priority` on the LCP image and `sizes` on responsive images.
- `next/font` for self-hosted fonts without layout shift.
- `next/dynamic` for heavy client components below the fold.
- Check bundle size with `@next/bundle-analyzer`.

## Redirects and hosts

Redirects in `next.config` (`redirects()`) or middleware. Enforce the canonical host format (www or non-www) in middleware or in the hosting settings.
