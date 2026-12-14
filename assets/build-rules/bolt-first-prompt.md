# Bolt: eerste prompt met SEO-fundament

Gebruik dit als (deel van) de eerste prompt van een nieuw Bolt-project. Vul de [velden] in. Voeg daarna `AGENTS.md` uit deze map toe aan de projectroot, zodat de regels in het project blijven staan.

---
Bouw [korte omschrijving van de site] als [Astro met statische output / Next.js App Router met statische generatie]. Geen client-side gerenderde single-page app: de content moet in de HTML staan zonder JavaScript, omdat zoekmachines en AI-crawlers de site moeten kunnen lezen.

Zet vanaf het begin op:
1. Eén configuratiebestand met SITE_URL = [https://www.voorbeeld.be], bedrijfsnaam, adres en sociale profielen.
2. Een SEO-component of metadata-helper die per pagina verplicht title en description vraagt en canonical, Open Graph en hreflang automatisch invult.
3. Een layout met header, nav, main en footer, en navigatie met echte links.
4. Een automatisch gegenereerde sitemap.xml en een robots.txt die naar de sitemap verwijst.
5. Een echte 404-pagina met status 404.
6. Organization- en WebSite-JSON-LD in de layout.
7. [Bij meertaligheid: routes met /nl/ en /fr/ prefix en hreflang.]

Pagina's: [lijst]. Elke pagina krijgt een unieke title, description en één H1.
---
