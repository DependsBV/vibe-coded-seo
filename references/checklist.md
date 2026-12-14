# Basischecklist

Geldt voor elke site, ongeacht type. Elk punt heeft een test. Noteer per punt: OK, probleem (met URL of bestand), of niet van toepassing.

## Inhoud

1. Indexeerbaarheid
2. Meta per route
3. Links en navigatie
4. Statuscodes en URL-hygiëne
5. Hosts en canonicals
6. Sitemap en robots.txt
7. Structured data (basis)
8. Taal en hreflang
9. Performance
10. Afbeeldingen en media
11. Toegankelijkheid die SEO raakt
12. Analytics en consent

---

## 1. Indexeerbaarheid

- **Geen onbedoelde noindex.** Builders en starters zetten soms `noindex` in de layout tijdens ontwikkeling en vergeten het weg te halen. Test: `render_diff.py` toont de robots-meta; controleer ook de `X-Robots-Tag`-header.
- **Hoofdcontent in ruwe HTML.** Zie de rendering-gate in SKILL.md.
- **Geen content achter interactie.** Tabs, accordions, "lees meer" en modals mogen content visueel verbergen, maar de tekst moet in de DOM staan bij de eerste render. Test: zoek een zin uit de verborgen content in de ruwe HTML.
- **Geen infinite scroll zonder gepagineerde fallback.** Elke lijstpagina moet bereikbaar zijn via `?page=2` of `/page/2` met echte links.

## 2. Meta per route

Het meest voorkomende probleem in vibe-coded sites: één title en description uit `index.html` of de root-layout voor alle pagina's.

- **Unieke title per pagina**, 50 tot 60 tekens als richtwaarde, belangrijkste term vooraan, merknaam achteraan.
- **Unieke meta description per pagina**, rond 150 tot 160 tekens, beschrijvend en niet als zoekwoordenlijst.
- **Één H1 per pagina** die het onderwerp benoemt. AI-generators maken de H1 vaak een slogan ("Build the future"). Stel een beschrijvende H1 voor, eventueel met de slogan als subtitel.
- **Logische koppenstructuur.** Koppen niet kiezen op lettergrootte. Componentbibliotheken gebruiken soms `h2` voor kaarttitels in grote aantallen.
- **Open Graph en Twitter Card** per pagina (og:title, og:description, og:image, og:url). Social bots voeren meestal geen JS uit, dus ook dit moet server-side.
- **`<html lang>`** correct ingesteld.

Test: `render_diff.py` op meerdere routes en vergelijk de titles.

## 3. Links en navigatie

- **Echte links.** Navigatie moet `<a href="/pad">` zijn. In AI-code zie je vaak `<button onClick={() => navigate('/pad')}>` of klikbare `div`'s. Crawlers volgen die niet. In React Router: `<Link>`, in Next.js: `<Link>`, die renderen beide een `<a>`.
- **Geen hash-routing** (`/#/pagina`). Alles na `#` wordt door zoekmachines genegeerd.
- **Interne links naar belangrijke pagina's** vanuit navigatie, footer en contextueel in de tekst. Een pagina die nergens naar gelinkt wordt (orphan), wordt slecht gevonden.
- **Beschrijvende ankerteksten** in plaats van "klik hier" of "lees meer".
- **Broodkruimels** op diepere structuren, met BreadcrumbList-schema.
- **Externe links** naar bronnen waar relevant; `rel="nofollow"` of `sponsored` alleen waar het hoort.

Test: `render_diff.py` telt interne links in ruwe en gerenderde HTML. Een groot verschil wijst op JS-navigatie.

## 4. Statuscodes en URL-hygiëne

- **Echte 404.** Een SPA met een catch-all route geeft voor elke URL een 200 met een "pagina niet gevonden"-component. Dat is een soft 404. Test: `crawl_check.py` vraagt een willekeurige onbestaande URL op.
- **Eén variant per URL.** http naar https, www of non-www, trailing slash of niet, hoofdletters: één canonieke vorm, de rest 301 erheen.
- **301 voor verplaatste pagina's**, geen 302 of JS-redirect.
- **Leesbare, stabiele slugs** in kleine letters met koppeltekens, zonder ID's of query-parameters waar het kan.
- **Parameters onder controle**: tracking- en sorteerparameters mogen geen indexeerbare duplicaten opleveren.

## 5. Hosts en canonicals

- **Builder- en preview-hosts niet indexeerbaar.** Denk aan `*.lovable.app`, `*.bolt.new`, `*.vercel.app`, `*.netlify.app`, `*.replit.app`, `*.pages.dev` en preview-deploys per branch. Oplossing: 301 naar het eigen domein waar het platform dat toelaat, anders minstens een canonical naar het eigen domein, en bij voorkeur `X-Robots-Tag: noindex` op niet-productiehosts.
- **Self-referencing canonical** op elke indexeerbare pagina, absoluut, met het productiedomein. Niet hardcoded naar de homepage voor alle pagina's (een vaak gemaakte fout in templates).
- **Canonical in de ruwe HTML**, niet via JavaScript gezet.

Test: `crawl_check.py --hosts host1,host2` controleert opgegeven extra hosts.

## 6. Sitemap en robots.txt

- **XML-sitemap** met alle indexeerbare, canonieke URL's met status 200, en niets anders. Gegenereerd in de build of dynamisch, zodat nieuwe pagina's automatisch meekomen. Een handgeschreven statische sitemap veroudert.
- **`lastmod`** alleen als het een echte wijzigingsdatum is, niet de builddatum voor alle URL's.
- **Sitemap-index** bij meer dan 50.000 URL's of per contenttype.
- **robots.txt** op `/robots.txt` met status 200, verwijzing naar de sitemap, en geen onbedoelde `Disallow: /`.
- **JS- en CSS-bestanden niet blokkeren**, anders kan Google niet renderen.
- Beslis bewust over AI-bots, zie `geo.md`.

## 7. Structured data (basis)

Voor elke site:
- **Organization** (of LocalBusiness-subtype) op de homepage met naam, logo, url, sameAs (sociale profielen, KBO-, LinkedIn- of Wikipedia-pagina waar van toepassing) en contactgegevens.
- **WebSite** op de homepage.
- **BreadcrumbList** op diepere pagina's.

Typespecifieke schema's staan in de site-type-modules. Regels:
- JSON-LD in de ruwe HTML, niet geïnjecteerd na hydratatie.
- Alleen markeren wat zichtbaar op de pagina staat.
- Valideren met de Rich Results Test of de Schema.org-validator.

## 8. Taal en hreflang

Relevant voor meertalige sites (in België vaak NL en FR, soms EN en DE).

- **Elke taal op een eigen URL** (`/nl/`, `/fr/` of aparte domeinen). Taalwissel via state of cookie zonder URL-wijziging maakt de tweede taal onvindbaar.
- **hreflang** wederkerig op alle taalversies, inclusief een verwijzing naar zichzelf, met correcte codes (`nl-BE`, `fr-BE`, `nl-NL`) en eventueel `x-default`.
- **Geen automatische redirect op basis van IP of browsertaal** zonder alternatief; crawlers komen vaak uit de VS en zien dan alleen één taal.
- **Vertaalde slugs en meta**, niet alleen vertaalde body.

## 9. Performance

- **LCP**: hero-afbeelding niet lazy loaden, wel `fetchpriority="high"`, juiste afmetingen, modern formaat.
- **CLS**: width en height of aspect-ratio op afbeeldingen en embeds, fonts met `font-display: swap` en bij voorkeur zelf gehost en gepreload.
- **INP**: grote JS-bundles opsplitsen, zware componenten (animaties, kaarten, carousels) uitstellen. AI-builders voegen vaak grote animatie- en iconenbibliotheken volledig toe.
- **Onnodige dependencies** opsporen: meerdere iconensets, ongebruikte UI-componenten, moment.js en vergelijkbare.
- Meten met PageSpeed Insights of Lighthouse op mobiel, en waar beschikbaar veldgegevens (CrUX) gebruiken boven labdata.

## 10. Afbeeldingen en media

- Beschrijvende **alt**-tekst op inhoudelijke afbeeldingen, lege alt op decoratieve.
- **Beschrijvende bestandsnamen** in plaats van `image-1.png` of hashes waar de builder dat toelaat.
- **WebP of AVIF**, responsieve `srcset`.
- **Belangrijke tekst niet in afbeeldingen.** AI-builders maken soms hero's met tekst in een gegenereerde afbeelding.
- Video: eigen thumbnail, VideoObject-schema als de video centraal staat.

## 11. Toegankelijkheid die SEO raakt

- Semantische HTML: `header`, `nav`, `main`, `article`, `footer`.
- Formulierlabels, knoppen met tekst of `aria-label`.
- Voldoende contrast. Niet direct een rankingfactor, wel gebruikerssignaal en vaak een wettelijke verplichting (European Accessibility Act).

## 12. Analytics en consent

- Analytics en Search Console gekoppeld en geverifieerd op het productiedomein.
- In de EU: consentbanner die analytics pas na toestemming laadt, of Consent Mode correct ingesteld.
- De consentbanner mag de hoofdcontent niet uit de ruwe HTML duwen of LCP blokkeren.
