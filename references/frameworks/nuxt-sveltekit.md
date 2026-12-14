# Nuxt and SvelteKit

Both render on the server by default. The points of attention are similar to Next.js: keep content server-side, set metadata per route, and make sure status codes are real.

## Nuxt

- **Rendering:** SSR by default. `routeRules` for static pre-rendering (`prerender: true`) or ISR per route. Avoid `ssr: false` on content routes and `<ClientOnly>` around substantive content.
- **Data:** `useFetch` or `useAsyncData`, so that data is fetched on the server.
- **Meta:** `useSeoMeta()` and `useHead()` per page; `app.head` in `nuxt.config` for defaults.
- **404:** `throw createError({ statusCode: 404 })` in the page or the data fetch.
- **Sitemap and robots:** the modules `@nuxtjs/sitemap` and `@nuxtjs/robots`, or the `@nuxtjs/seo` bundle. Set the site URL.
- **i18n:** `@nuxtjs/i18n` with a prefix strategy and automatic hreflang.

## SvelteKit

- **Rendering:** SSR by default. `export const prerender = true` in `+page.ts` or `+layout.ts` for static routes. Avoid `export const ssr = false` on content routes.
- **Data:** `load` in `+page.server.ts` or `+page.ts`.
- **Meta:** `<svelte:head>` per page, ideally through a reusable SEO component.
- **404:** `error(404, 'Not found')` from `@sveltejs/kit` in `load`.
- **Sitemap and robots:** endpoints `src/routes/sitemap.xml/+server.ts` and `robots.txt/+server.ts`.
- **Adapter:** with `adapter-static`, all routes must be prerenderable; check the fallback page and the host's 404 handling.
