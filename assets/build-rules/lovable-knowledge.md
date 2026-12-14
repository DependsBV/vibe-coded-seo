# Lovable project knowledge: SEO and GEO

Paste the text between the lines into Project Settings > Knowledge (or into workspace knowledge for all projects). Fill in the [fields]. Alternative: upload the full skill as a custom skill via Settings > Skills.

---
SEO and AI visibility are requirements for this site.
Domain: [https://www.example.com]. Type: [site type]. Languages: [nl-BE, fr-BE].

- Every route has a head() with a unique title, meta description, absolute canonical on the domain and Open Graph tags.
- Page data comes from the route loader, so it is in the HTML server-side. Do not fetch content in useEffect.
- Navigation always with <Link>, never navigate() on buttons.
- Nonexistent pages return status 404 via notFound().
- /sitemap.xml and /robots.txt are generated dynamically; new pages and [blog posts/products] are added to the sitemap automatically.
- JSON-LD via head() scripts: Organization in the root, [Service/Article/Product] per page type. Only real, visible data.
- One H1 per page that describes the topic. Never put important text in images.
- Images with alt, width and height, WebP.
- Multilingual: /nl/ and /fr/ prefix, hreflang on every page, translated slugs.
- After every new page, report whether title, description, H1, canonical, sitemap and schema are in order.
---
