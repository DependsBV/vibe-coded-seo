# Nuxt en SvelteKit

Beide renderen standaard op de server. De aandachtspunten zijn vergelijkbaar met Next.js: houd content server-side, zet metadata per route, en zorg voor echte statuscodes.

## Nuxt

- **Rendering:** SSR standaard. `routeRules` voor statische pre-rendering (`prerender: true`) of ISR per route. Vermijd `ssr: false` op contentroutes en `<ClientOnly>` rond inhoudelijke content.
- **Data:** `useFetch` of `useAsyncData`, zodat data op de server wordt opgehaald.
- **Meta:** `useSeoMeta()` en `useHead()` per pagina; `app.head` in `nuxt.config` voor defaults.
- **404:** `throw createError({ statusCode: 404 })` in de pagina of de data-fetch.
- **Sitemap en robots:** de modules `@nuxtjs/sitemap` en `@nuxtjs/robots`, of de bundel `@nuxtjs/seo`. Stel de site-URL in.
- **i18n:** `@nuxtjs/i18n` met prefixstrategie en automatische hreflang.

## SvelteKit

- **Rendering:** SSR standaard. `export const prerender = true` in `+page.ts` of `+layout.ts` voor statische routes. Vermijd `export const ssr = false` op contentroutes.
- **Data:** `load` in `+page.server.ts` of `+page.ts`.
- **Meta:** `<svelte:head>` per pagina, idealiter via een herbruikbaar SEO-component.
- **404:** `error(404, 'Not found')` uit `@sveltejs/kit` in `load`.
- **Sitemap en robots:** endpoints `src/routes/sitemap.xml/+server.ts` en `robots.txt/+server.ts`.
- **Adapter:** bij `adapter-static` moeten alle routes pre-renderbaar zijn; controleer de fallback-pagina en de 404-afhandeling van de host.
