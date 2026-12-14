# Marketplace and directory

Job sites, real estate platforms, overviews of suppliers or businesses, comparison sites, platforms with user-generated content.

## Priorities

1. A quality threshold for indexing
2. Crawl budget and internal linking at scale
3. Landing pages for combinations with search demand (type plus location)
4. Handling of expired listings

## Quality threshold

Not every listing or profile page deserves indexing. Set up rules, for example: indexable if there is a description of at least a certain number of words, an image and contact details. Empty or nearly empty pages get `noindex` until they are filled in. That protects the perceived quality of the whole site.

## Combination pages

Pages such as "[category] in [city]" are often the most important landing pages. Only generate them where there is supply (at least a few listings) and give them their own intro. Without supply: do not generate them, or noindex.

## Scale

- Sitemaps split by type, with only indexable URLs.
- Hub pages (per category, per region) that link to listings, so that every listing is reachable within a few clicks.
- Search and filter results with arbitrary parameters not indexable.
- Server-side rendering is not optional here; a client-side marketplace is largely invisible to search engines.

## Expired listings

- Job or offer expired: optionally keep the page up briefly with a notice and alternatives, then 410 or 301 to the category. For JobPosting: fill in `validThrough` correctly and take the page down or remove the schema after expiry.

## Structured data

Depending on the listing type:

| Type | Schema | Rich result in Google |
|---|---|---|
| Jobs | `JobPosting` | Yes, Google for Jobs |
| Products from sellers | `Product` with `Offer` | Yes |
| Businesses or suppliers | `LocalBusiness` | Context |
| Events | `Event` | See `events.md` |
| Overview page | `ItemList`, `BreadcrumbList` | Breadcrumbs |

## GEO

AI systems use directories and marketplaces as a source for recommendations. Structured, consistent data per listing (category, location, price range, features) as text increases the chance that the platform is used as a source.
