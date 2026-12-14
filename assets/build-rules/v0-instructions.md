# v0 project instructions: SEO en GEO

Plak de tekst tussen de lijnen in de project instructions van het v0-project. Vul de [velden] in.

---
Deze site moet indexeerbaar en citeerbaar zijn voor zoekmachines en AI-systemen.
Domein: [https://www.voorbeeld.be]. Type: [sitetype]. Talen: [nl-BE].

- page.tsx en layout.tsx blijven servercomponenten. Zet 'use client' alleen in kleine interactieve componenten.
- Data ophalen in de servercomponent, niet in useEffect.
- metadataBase in de root-layout; generateMetadata per route met unieke title, description, alternates.canonical en openGraph.
- app/sitemap.ts en app/robots.ts dynamisch; robots disallow op niet-productieomgevingen.
- notFound() voor onbestaande items, zodat status 404 is.
- Navigatie met next/link. Afbeeldingen met next/image, priority op de LCP-afbeelding.
- JSON-LD als script in de servercomponent: Organization in de root-layout, [Service/Article/Product] per paginatype. Alleen echte, zichtbare gegevens.
- Eén beschrijvende H1 per pagina.
- Meld na elke nieuwe route of metadata, canonical, sitemap en schema in orde zijn.
---
