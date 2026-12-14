# Bolt: first prompt with an SEO foundation

Use this as (part of) the first prompt of a new Bolt project. Fill in the [fields]. Then add `AGENTS.md` from this folder to the project root, so the rules stay in the project.

---
Build [short description of the site] as [Astro with static output / Next.js App Router with static generation]. No client-side rendered single-page app: the content must be in the HTML without JavaScript, because search engines and AI crawlers must be able to read the site.

Set up from the start:
1. One configuration file with SITE_URL = [https://www.example.com], company name, address and social profiles.
2. An SEO component or metadata helper that requires a title and description per page and fills in canonical, Open Graph and hreflang automatically.
3. A layout with header, nav, main and footer, and navigation with real links.
4. An automatically generated sitemap.xml and a robots.txt that references the sitemap.
5. A real 404 page with status 404.
6. Organization and WebSite JSON-LD in the layout.
7. [For a multilingual setup: routes with /nl/ and /fr/ prefix and hreflang.]

Pages: [list]. Every page gets a unique title, description and one H1.
---
