# Bolt.new

**Last verified:** December 2026, based on external analyses from mid-2026. Check the current Bolt documentation before you pass on platform claims.

## Stack and rendering

Bolt usually generates a Vite + React SPA with client-side rendering. On request, Bolt can also set up other frameworks (Astro, Next.js, SvelteKit), and that determines the SEO options. Identify the framework through package.json; a `.bolt` folder points to a Bolt project.

In mid-2026, Bolt had no built-in SSR or prerender solution comparable to Lovable's. Assume client-side rendering until the rendering gate shows otherwise.

## Hosting

Bolt projects are often published through Netlify or on a `*.bolt.new` host. On Netlify, the Prerender extension is a quick fix for the rendering gate. Also check the indexability of the `*.netlify.app` host.

## Recommended approach

1. **New or small content site:** have Bolt set up the project in Astro or Next.js with static generation. That solves rendering structurally.
2. **Existing Vite SPA:** a prerender layer on the host (Netlify Prerender, Prerender.io, Bunny) or static pre-rendering in the build, see `frameworks/vite-spa.md`.
3. **Mature project with many pages:** export to GitHub and continue in code mode.

## Typical problems

The same as with the old Lovable stack: global meta in `index.html`, buttons instead of links, soft 404s caused by the SPA fallback (`/* /index.html 200` in `_redirects`), no sitemap, client-side loaded content.

Pay specific attention to the Netlify rule `/* /index.html 200`: it turns every nonexistent URL into a 200. With static pre-rendering per route, you can replace the catch-all with a real 404 page.

## Prompt mode

Use the same structure as in `lovable.md`: one change per prompt, routes by name, a verifiable result. For meta in a Vite SPA without prerendering, a prompt for `react-helmet-async` is not enough; without pre-rendering, crawlers do not see the tags. Fix the rendering first.
