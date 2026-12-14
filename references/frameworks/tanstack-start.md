# TanStack Start

Full-stack React framework with SSR, SSG and CSR per route. New Lovable projects run on it. The API has changed several times over recent versions: check the version in package.json and the current TanStack documentation before you write code.

## Rendering

- SSR is the default. Check that routes are not explicitly set to client-only (`ssr: false`), except where that is intentional (dashboards, account pages).
- Fetch data in the route's `loader`, not in `useEffect`. Only data from the loader is in the server-rendered HTML.
- Static pre-rendering is possible through the prerender option in the TanStack Start Vite plugin, with link crawling to find all routes. Useful for content pages that rarely change.

## Metadata per route

```ts
export const Route = createFileRoute('/services/$slug')({
  loader: ({ params }) => getService(params.slug),
  head: ({ loaderData }) => ({
    meta: [
      { title: `${loaderData.title} | Brand` },
      { name: 'description', content: loaderData.description },
      { property: 'og:title', content: loaderData.title },
    ],
    links: [{ rel: 'canonical', href: `https://www.example.com/services/${loaderData.slug}` }],
    scripts: [{ type: 'application/ld+json', children: JSON.stringify(serviceJsonLd(loaderData)) }],
  }),
  component: ServicePage,
});
```

The root route must render `<HeadContent />` in the `<head>`, otherwise the tags do not end up in the HTML. Check that first when meta is missing.

## 404

Throw `notFound()` in the loader when an item does not exist, and define a `notFoundComponent`. Check with `crawl_check.py` that the server status is actually 404.

## Sitemap and robots

Create server routes that generate `sitemap.xml` and `robots.txt` based on the routes and the database. The syntax for server routes differs per version; follow the documentation of the installed version.

## Links

Use `<Link to="...">` from TanStack Router; it renders an `<a href>`. Replace `navigate()` on buttons with links where navigation is concerned.
