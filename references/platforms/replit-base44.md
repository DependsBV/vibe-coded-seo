# Replit and Base44

**Last verified:** December 2026, based on external measurements from late 2026. Check the current documentation before you pass on platform claims.

External measurements show that sites on Replit and Base44 often return little readable text before scripts run. So treat them as client-side until the rendering gate proves otherwise.

## Replit

- **Stack varies widely** per project: Vite + React, Express with an SPA, Next.js, Flask or FastAPI with templates. Read `.replit`, package.json or requirements.txt and then choose the matching framework file.
- **Hosts:** `*.replit.app` and `*.repl.co`. Connect a custom domain and check canonicals and redirects.
- **Server present:** because Replit apps often already have a Node or Python server, server-side rendering of the most important pages (or templates in Flask/Express) is a feasible route.
- **Deployment type:** autoscale deploys can have a cold start that delays the first response. Take crawler timeouts into account at the rendering gate.

## Base44

- **Closed platform** with its own SDK (`@base44/sdk`) and hosting. You have limited control over the server response.
- **Work mainly in prompt mode**, or through a prerender layer at the DNS or CDN level.
- **Suited for apps, less so for content sites.** If SEO traffic is a main goal (blog, many landing pages), propose putting the marketing part on a separate, crawlable stack (for example Astro on the main domain) and the Base44 app on a subdomain such as `app.`.

## General for both

The same basic problems as other SPA builders: global meta, JS navigation, soft 404s, missing sitemap. See `checklist.md`.
