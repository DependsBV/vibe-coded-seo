# SEO and GEO rules for this project

<!-- Template from the vibe-coded-seo skill by Depends (depends.be). Fill in the [fields] and remove what does not apply. -->

## Project context
- Production domain: [https://www.example.com]
- Site type: [e.g. B2B service business with blog]
- Languages and markets: [nl-BE, fr-BE]
- Goal: [leads / sales / reach / local visits]

## Rendering
- All content pages render on the server or statically. Main content, title, meta, canonical, H1, internal links and JSON-LD are in the HTML the server returns, without JavaScript.
- Fetch page data in the server loader or server component, not in `useEffect` or a client fetch.
- Client-side rendering only for interactive parts (forms, filters, carousels) and for pages behind login.

## Every page
- Unique title and meta description, filled in via the central SEO helper. No page without both.
- One descriptive H1, logical heading order.
- Self-referencing canonical, absolute, on the production domain.
- Open Graph tags (title, description, image, url).
- For a multilingual setup: hreflang to all language versions, translated slug and meta, language prefix in the URL.

## Links and routing
- Navigation always with real links (`<a href>` or the framework's Link component). No `onClick` with `navigate()` for navigation.
- No hash routing.
- Nonexistent URLs return HTTP status 404, not 200.
- Moved pages get a 301 redirect.

## Sitemap and robots
- The sitemap is generated automatically from routes and content, with only indexable, canonical URLs.
- robots.txt references the sitemap. Non-production environments are noindex.
- Never block JS or CSS files.

## Structured data
- JSON-LD server-side, only for what is visible on the page. No made-up reviews, ratings, prices or addresses.
- Organization and WebSite in the root layout; BreadcrumbList on deeper pages.
- Per page type: [e.g. Service on service pages, Article on blog posts, Product on product pages].

## Images and performance
- Alt text on content images, width and height or aspect-ratio, WebP or AVIF.
- Do not lazy load the LCP image.
- Do not import complete icon or animation libraries for a handful of elements.

## GEO
- Core facts (prices or price range, address, hours, specifications, terms) as text in the HTML, not only in images or widgets.
- Start content pages with a direct answer to the core question.

## For every new page or route
Check and report: title, description, H1, canonical, server-rendered content, real links pointing to it, included in the sitemap, correct schema, images with alt.
