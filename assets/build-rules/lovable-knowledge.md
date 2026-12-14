# Lovable project knowledge: SEO en GEO

Plak de tekst tussen de lijnen in Project Settings > Knowledge (of in workspace knowledge voor alle projecten). Vul de [velden] in. Alternatief: upload de volledige skill als custom skill via Settings > Skills.

---
SEO- en AI-zichtbaarheid zijn vereisten voor deze site.
Domein: [https://www.voorbeeld.be]. Type: [sitetype]. Talen: [nl-BE, fr-BE].

- Elke route heeft een head() met unieke title, meta description, absolute canonical op het domein en Open Graph-tags.
- Paginadata komt uit de route-loader, zodat ze server-side in de HTML staat. Geen content ophalen in useEffect.
- Navigatie altijd met <Link>, nooit navigate() op knoppen.
- Onbestaande pagina's geven status 404 via notFound().
- /sitemap.xml en /robots.txt worden dynamisch gegenereerd; nieuwe pagina's en [blogposts/producten] komen automatisch in de sitemap.
- JSON-LD via head() scripts: Organization in de root, [Service/Article/Product] per paginatype. Alleen echte, zichtbare gegevens.
- Eén H1 per pagina die het onderwerp beschrijft. Belangrijke tekst nooit in afbeeldingen.
- Afbeeldingen met alt, width en height, WebP.
- Meertalig: /nl/ en /fr/ prefix, hreflang op elke pagina, vertaalde slugs.
- Meld na elke nieuwe pagina of title, description, H1, canonical, sitemap en schema in orde zijn.
---
