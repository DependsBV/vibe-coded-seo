# Vite + React SPA (React Router)

The default output of older Lovable projects, Bolt and many quick prototypes. The server sends `index.html` with an empty `<div id="root">`. Everything that follows depends on JavaScript.

## Decision tree

1. **Is SEO traffic important for this site?** No (internal tool, app behind a login): limit yourself to meta on the landing page, noindex on the app, and stop here.
2. **How many pages, and how often does the content change?**
   - Few pages, few changes: static pre-rendering in the build.
   - Many pages or content from a database: a prerender layer on the host, or migration.
3. **Code access and time for a migration?** For a content site that needs to grow, migrating to Astro (content site), Next.js or TanStack Start (more app logic) is the structural solution. Propose it with the trade-offs; do not carry it out without confirmation.

## Option A: static pre-rendering in the build

Generates an HTML file per route with the rendered content. Possible tools: `vite-react-ssg`, or a custom script that renders the build per route with Playwright and writes it out. Check whether the chosen library is still maintained and compatible with the React and React Router versions; `react-snap`, for example, is no longer maintained.

Points of attention:
- Every route must be known to the build (a list of slugs from the database or the CMS).
- Data that is fetched in the browser must be available during the pre-render, otherwise there is a spinner in the HTML.
- After pre-rendering: replace the catch-all fallback (`/* /index.html 200`) with a real 404 page.

## Option B: prerender layer on the host

A service that serves a rendered version to bots (Prerender.io, Netlify Prerender, Bunny Optimizer, DNS solutions for builders). Fast and without code changes. Downsides: extra cost, a cache that lags behind changes, and it does not solve performance for users. After installation, check with `render_diff.py` using different user agents (`--ua googlebot`, `--ua gptbot`).

## Meta

Use `react-helmet-async` or React 19's built-in `<title>` and `<meta>` support per page. This only has an effect for crawlers if option A or B is active. Without pre-rendering, AI bots only see what is in `index.html`; put at least a good title, description and Organization schema for the homepage there.

## Other points

- `BrowserRouter`, never `HashRouter`.
- `<Link>` for navigation.
- Generate the sitemap in a build script based on the routes and the content.
- Code splitting per route with `lazy()` to keep the initial bundle small.
