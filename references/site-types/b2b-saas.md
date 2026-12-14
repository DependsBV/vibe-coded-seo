# B2B en SaaS

## Prioriteiten

1. Marketingsite volledig crawlbaar, app en login niet indexeerbaar
2. Pagina-architectuur die de beslissingsreis volgt: features, use cases, sectoren, integraties, pricing, vergelijkingen
3. Duidelijke entiteitsinformatie en bewijs (cases, klanten, certificeringen)
4. Docs, helpcenter en changelog indexeerbaar als ze bestaan

## Marketing en app scheiden

Vibe-coded SaaS-producten zitten vaak in één codebase: landingspagina, login en dashboard. Zorg dat:
- app-routes (`/dashboard`, `/app`, `/settings`, `/login`, `/signup` als formulier) `noindex` krijgen en niet in de sitemap staan;
- de marketingpagina's server-side of statisch renderen, ook als de app client-side mag blijven;
- bij voorkeur de app op een subdomein (`app.`) staat, zodat de marketingsite op een contentvriendelijke stack kan.

## Pagina-architectuur

| Paginatype | Doel |
|---|---|
| Feature-pagina's | Eén functie per pagina, met wat het oplost |
| Use case- of oplossingpagina's | Per probleem of job-to-be-done |
| Sectorpagina's | Per doelsector, met relevante cases |
| Integratiepagina's | Per integratie een eigen pagina ("X + HubSpot") |
| Pricing | Prijzen of prijsrange als tekst, wat inbegrepen is |
| Vergelijkingen en alternatieven | "X vs Y", "alternatieven voor Y" |
| Cases | Per klant, met concrete resultaten |

AI-generators maken vaak één lange homepage met alles. Stel voor om die op te splitsen in aparte, linkbare pagina's.

## Structured data

| Pagina | Schema | Rich result in Google |
|---|---|---|
| Homepage | `Organization`, `WebSite` | Context |
| Product of pricing | `SoftwareApplication` (applicationCategory, operatingSystem, offers) | Beperkt; rich results voor software-apps zijn mogelijk met ratings, verder vooral context |
| Docs of artikels | `TechArticle` of `Article` | Beperkt |
| Cases | `Article` met `about` naar de klant | Context |

Gebruik `assets/schema/software-application.json`.

## Typische fouten

- Login- en dashboardroutes indexeerbaar, of de hele app achter een catch-all route met 200-status.
- Pricing als client-side component die prijzen uit Stripe haalt.
- Changelog en docs op een aparte tool zonder link vanaf de site.
- Demo-boekingsformulier als enige conversiepad, zonder content die vragen beantwoordt.

## GEO

- Vergelijkings- en alternatievenpagina's worden in B2B veel geciteerd. Wees eerlijk en feitelijk over concurrenten.
- Concrete cijfers: aantal klanten, integraties, uptime, certificeringen (ISO 27001, SOC 2), datalocatie (EU-hosting is een sterk argument in de Benelux).
- Use cases per sector met klantnamen waar toegestaan.
