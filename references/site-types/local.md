# Local business

Shops, restaurants and cafes, practices, salons, garages, offices with one or more locations.

## Priorities

1. NAP (name, address, phone) consistent and as text on the site
2. One page per location when there are multiple locations
3. LocalBusiness schema with the right subtype
4. Alignment with Google Business Profile

## Location pages

Per location, its own URL with:
- the full NAP as text
- opening hours, including exceptional hours (public holidays)
- a map (an embed is fine, but the address must also be there as text)
- unique content: team, specific services, accessibility, parking, local info
- a link to the Google Business Profile and reviews

No copies with only a different place name; that creates thin content.

An overview page with all locations, linked in a crawlable way (not a map that only works through JS).

## Structured data

Use the most specific subtype that fits (`Restaurant`, `Dentist`, `AutoRepair`, `RealEstateAgent`, `Store`, ...). Per location page, a separate `LocalBusiness` with `address`, `geo`, `openingHoursSpecification`, `telephone`, `url`, and `parentOrganization` pointing to the main organization.

Use `assets/schema/local-business.json`.

| Schema | Rich result in Google |
|---|---|
| `LocalBusiness` | Supports local context; the Google Business Profile is more decisive for local results |
| `Restaurant` with `menu`, `servesCuisine`, `acceptsReservations` | Context |

## Typical mistakes

- Address and hours only in a map widget or image.
- Opening hours hardcoded in several places that do not match.
- Locations only reachable through a search function or map.
- Phone number not clickable (`tel:`) on mobile.

## GEO

AI systems answer "where can I get [service] in [place]". They combine the site with Google Business Profile, review platforms and directories. Make sure the data is consistent everywhere, and that there is text describing what sets the business apart (specializations, price level, who it is for).
