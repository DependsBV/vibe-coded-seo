# Base checklist

Applies to every site, regardless of type. Every item has a test. For each item, record: OK, problem (with URL or file), or not applicable.

## Contents

1. Indexability
2. Meta per route
3. Links and navigation
4. Status codes and URL hygiene
5. Hosts and canonicals
6. Sitemap and robots.txt
7. Structured data (basics)
8. Language and hreflang
9. Performance
10. Images and media
11. Accessibility that affects SEO
12. Analytics and consent

---

## 1. Indexability

- **No unintended noindex.** Builders and starters sometimes set `noindex` in the layout during development and forget to remove it. Test: `render_diff.py` shows the robots meta; also check the `X-Robots-Tag` header.
- **Main content in raw HTML.** See the rendering gate in SKILL.md.
- **No content behind interaction.** Tabs, accordions, "read more" and modals may hide content visually, but the text must be in the DOM on the first render. Test: search for a sentence from the hidden content in the raw HTML.
- **No infinite scroll without a paginated fallback.** Every list page must be reachable via `?page=2` or `/page/2` with real links.

## 2. Meta per route

The most common problem in vibe-coded sites: one title and description from `index.html` or the root layout for all pages.

- **Unique title per page**, 50 to 60 characters as a guideline, most important term first, brand name last.
- **Unique meta description per page**, around 150 to 160 characters, descriptive and not a keyword list.
- **One H1 per page** that names the topic. AI generators often make the H1 a slogan ("Build the future"). Suggest a descriptive H1, optionally with the slogan as a subtitle.
- **Logical heading structure.** Do not choose headings based on font size. Component libraries sometimes use `h2` for card titles in large numbers.
- **Open Graph and Twitter Card** per page (og:title, og:description, og:image, og:url). Social bots usually do not execute JS, so this must also be server-side.
- **`<html lang>`** set correctly.

Test: `render_diff.py` on several routes and compare the titles.

## 3. Links and navigation

- **Real links.** Navigation must be `<a href="/path">`. In AI code you often see `<button onClick={() => navigate('/path')}>` or clickable `div`s. Crawlers do not follow those. In React Router: `<Link>`, in Next.js: `<Link>`, both of which render an `<a>`.
- **No hash routing** (`/#/page`). Search engines ignore everything after `#`.
- **Internal links to important pages** from navigation, footer and in context within the text. A page that nothing links to (orphan) is hard to find.
- **Descriptive anchor texts** instead of "click here" or "read more".
- **Breadcrumbs** on deeper structures, with BreadcrumbList schema.
- **External links** to sources where relevant; `rel="nofollow"` or `sponsored` only where appropriate.

Test: `render_diff.py` counts internal links in raw and rendered HTML. A large difference points to JS navigation.

## 4. Status codes and URL hygiene

- **Real 404.** A SPA with a catch-all route returns a 200 with a "page not found" component for every URL. That is a soft 404. Test: `crawl_check.py` requests a random nonexistent URL.
- **One variant per URL.** http to https, www or non-www, trailing slash or not, uppercase: one canonical form, the rest 301 to it.
- **301 for moved pages**, no 302 or JS redirect.
- **Readable, stable slugs** in lowercase with hyphens, without IDs or query parameters where possible.
- **Parameters under control**: tracking and sort parameters must not create indexable duplicates.

## 5. Hosts and canonicals

- **Builder and preview hosts not indexable.** Think of `*.lovable.app`, `*.bolt.new`, `*.vercel.app`, `*.netlify.app`, `*.replit.app`, `*.pages.dev` and per-branch preview deploys. Solution: 301 to the site's own domain where the platform allows it, otherwise at least a canonical to that domain, and preferably `X-Robots-Tag: noindex` on non-production hosts.
- **Self-referencing canonical** on every indexable page, absolute, with the production domain. Not hardcoded to the homepage for all pages (a common mistake in templates).
- **Canonical in the raw HTML**, not set via JavaScript.

Test: `crawl_check.py --hosts host1,host2` checks the given extra hosts.

## 6. Sitemap and robots.txt

- **XML sitemap** with all indexable, canonical URLs with status 200, and nothing else. Generated in the build or dynamically, so new pages are included automatically. A handwritten static sitemap goes out of date.
- **`lastmod`** only if it is a real modification date, not the build date for all URLs.
- **Sitemap index** for more than 50,000 URLs or per content type.
- **robots.txt** at `/robots.txt` with status 200, a reference to the sitemap, and no unintended `Disallow: /`.
- **Do not block JS and CSS files**, otherwise Google cannot render.
- Decide deliberately about AI bots, see `geo.md`.

## 7. Structured data (basics)

For every site:
- **Organization** (or a LocalBusiness subtype) on the homepage with name, logo, url, sameAs (social profiles, KBO, LinkedIn or Wikipedia pages where applicable) and contact details.
- **WebSite** on the homepage.
- **BreadcrumbList** on deeper pages.

Type-specific schemas are in the site type modules. Rules:
- JSON-LD in the raw HTML, not injected after hydration.
- Only mark up what is visible on the page.
- Validate with the Rich Results Test or the Schema.org validator.

## 8. Language and hreflang

Relevant for multilingual sites (in Belgium often NL and FR, sometimes EN and DE).

- **Each language on its own URL** (`/nl/`, `/fr/` or separate domains). Switching language via state or cookie without a URL change makes the second language impossible to find.
- **hreflang** reciprocal on all language versions, including a reference to itself, with correct codes (`nl-BE`, `fr-BE`, `nl-NL`) and optionally `x-default`.
- **No automatic redirect based on IP or browser language** without an alternative; crawlers often come from the US and then see only one language.
- **Translated slugs and meta**, not just a translated body.

## 9. Performance

- **LCP**: do not lazy load the hero image, do use `fetchpriority="high"`, correct dimensions, modern format.
- **CLS**: width and height or aspect-ratio on images and embeds, fonts with `font-display: swap` and preferably self-hosted and preloaded.
- **INP**: split large JS bundles, defer heavy components (animations, maps, carousels). AI builders often add large animation and icon libraries in full.
- **Track down unnecessary dependencies**: multiple icon sets, unused UI components, moment.js and similar.
- Measure with PageSpeed Insights or Lighthouse on mobile, and where available use field data (CrUX) over lab data.

## 10. Images and media

- Descriptive **alt** text on content images, empty alt on decorative ones.
- **Descriptive file names** instead of `image-1.png` or hashes where the builder allows it.
- **WebP or AVIF**, responsive `srcset`.
- **No important text in images.** AI builders sometimes make heroes with text in a generated image.
- Video: own thumbnail, VideoObject schema if the video is central.

## 11. Accessibility that affects SEO

- Semantic HTML: `header`, `nav`, `main`, `article`, `footer`.
- Form labels, buttons with text or `aria-label`.
- Sufficient contrast. Not directly a ranking factor, but a user signal and often a legal requirement (European Accessibility Act).

## 12. Analytics and consent

- Analytics and Search Console connected and verified on the production domain.
- In the EU: a consent banner that loads analytics only after consent, or Consent Mode set up correctly.
- The consent banner must not push the main content out of the raw HTML or block LCP.
