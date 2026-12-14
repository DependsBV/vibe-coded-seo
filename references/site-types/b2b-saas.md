# B2B and SaaS

## Priorities

1. Marketing site fully crawlable, app and login not indexable
2. A page architecture that follows the decision journey: features, use cases, industries, integrations, pricing, comparisons
3. Clear entity information and proof (case studies, customers, certifications)
4. Docs, help center and changelog indexable if they exist

## Separate marketing and app

Vibe-coded SaaS products often live in one codebase: landing page, login and dashboard. Make sure that:
- app routes (`/dashboard`, `/app`, `/settings`, `/login`, `/signup` as a form) get `noindex` and are not in the sitemap;
- the marketing pages render server-side or statically, even if the app may remain client-side;
- preferably, the app is on a subdomain (`app.`), so that the marketing site can be on a content-friendly stack.

## Page architecture

| Page type | Purpose |
|---|---|
| Feature pages | One feature per page, with what it solves |
| Use case or solution pages | Per problem or job-to-be-done |
| Industry pages | Per target industry, with relevant case studies |
| Integration pages | A separate page per integration ("X + HubSpot") |
| Pricing | Prices or price range as text, what is included |
| Comparisons and alternatives | "X vs Y", "alternatives to Y" |
| Case studies | Per customer, with concrete results |

AI generators often create one long homepage with everything. Propose splitting it into separate, linkable pages.

## Structured data

| Page | Schema | Rich result in Google |
|---|---|---|
| Homepage | `Organization`, `WebSite` | Context |
| Product or pricing | `SoftwareApplication` (applicationCategory, operatingSystem, offers) | Limited; rich results for software apps are possible with ratings, otherwise mainly context |
| Docs or articles | `TechArticle` or `Article` | Limited |
| Case studies | `Article` with `about` pointing to the customer | Context |

Use `assets/schema/software-application.json`.

## Typical mistakes

- Login and dashboard routes indexable, or the whole app behind a catch-all route with a 200 status.
- Pricing as a client-side component that fetches prices from Stripe.
- Changelog and docs on a separate tool without a link from the site.
- A demo booking form as the only conversion path, without content that answers questions.

## GEO

- Comparison and alternatives pages are cited a lot in B2B. Be honest and factual about competitors.
- Concrete numbers: number of customers, integrations, uptime, certifications (ISO 27001, SOC 2), data location (EU hosting is a strong argument in the Benelux).
- Use cases per industry with customer names where permitted.
