# Leadgen en dienstverleners

Agencies, consultants, aannemers, advocaten, accountants, opleiders. Doel: aanvragen en contact.

## Prioriteiten

1. Eén pagina per dienst, niet alle diensten op één pagina
2. Bewijs: cases, referenties, team, certificeringen
3. Conversiepaden die werken en meetbaar zijn
4. Lokale signalen als het werkgebied regionaal is (zie ook `local.md`)

## Diensten

- Per dienst: wat het is, voor wie, aanpak, resultaat, prijsindicatie of wat de prijs bepaalt, FAQ, call-to-action.
- Subdiensten als aparte pagina's als er zoekvraag op zit.
- Interne links tussen verwante diensten en naar relevante cases.

## Bewijs en E-E-A-T

- Cases met klantnaam (waar toegestaan), uitgangssituatie, aanpak en resultaat.
- Teampagina's met naam, rol, ervaring en links naar LinkedIn.
- Auteursvermelding bij blogs en kennisartikels.
- Echte reviews, bij voorkeur verwijzend naar een extern platform (Google, Trustpilot).

## Conversie

- Formulieren die server-side valideren en zonder JS-fouten verzenden. Test het formulier daadwerkelijk.
- Bedankpagina of event voor conversiemeting.
- Contactgegevens (telefoon, e-mail, adres) als tekst, niet alleen in een formulier.

## Structured data

| Pagina | Schema | Rich result in Google |
|---|---|---|
| Homepage | `Organization` of `ProfessionalService` (of een specifieker LocalBusiness-subtype) | Context, lokale resultaten |
| Dienst | `Service` met `provider` en `areaServed` | Context |
| Team | `Person` met `worksFor`, `jobTitle`, `sameAs` | Context |
| Cases en artikels | `Article` | Beperkt |

Gebruik `assets/schema/service.json`.

## Typische fouten

- One-pager met ankers (`/#diensten`) in plaats van aparte pagina's.
- Generieke AI-copy zonder concrete details, klantnamen of cijfers.
- Testimonials zonder naam of bron.
- Formulier dat client-side naar een niet-werkende endpoint post.

## GEO

AI-systemen beantwoorden vragen als "beste [dienst] in [regio]" of "welk bureau voor [probleem]". Help ze met:
- expliciete vermelding van werkgebied, specialisaties en sectoren;
- feiten over het bedrijf (oprichtingsjaar, teamgrootte, klanten);
- vermeldingen op externe bronnen (directories, brancheorganisaties, pers).
