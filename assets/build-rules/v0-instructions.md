# v0 project instructions: SEO and GEO

Paste the text between the lines into the project instructions of the v0 project. Fill in the [fields].

---
This site must be indexable and citable for search engines and AI systems.
Domain: [https://www.example.com]. Type: [site type]. Languages: [nl-BE].

- page.tsx and layout.tsx remain server components. Put 'use client' only in small interactive components.
- Fetch data in the server component, not in useEffect.
- metadataBase in the root layout; generateMetadata per route with a unique title, description, alternates.canonical and openGraph.
- app/sitemap.ts and app/robots.ts dynamic; robots disallow on non-production environments.
- notFound() for nonexistent items, so the status is 404.
- Navigation with next/link. Images with next/image, priority on the LCP image.
- JSON-LD as a script in the server component: Organization in the root layout, [Service/Article/Product] per page type. Only real, visible data.
- One descriptive H1 per page.
- After every new route, report whether metadata, canonical, sitemap and schema are in order.
---
