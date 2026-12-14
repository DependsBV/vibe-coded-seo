# Ecommerce

## Priorities

1. Product and category pages fully in raw HTML (name, price, stock, description, specifications)
2. Faceted navigation and parameters under control
3. Category pages as the strongest landing pages
4. Product schema with correct Offer data
5. Handling of sold-out and removed products

## Facets and filters

The biggest risk for online stores at scale. Every combination of filters (color, size, price, brand, sorting) can produce its own URL. Result: thousands of thin or duplicate URLs that waste crawl budget.

Decide per facet:
- **Indexable** if there is search volume on the combination ("black sneakers", "Nike running shoes"): its own static URL, its own title, H1 and text, included in the sitemap.
- **Not indexable** for the rest: no crawlable links (filters as a form or a button without href), or a canonical to the base category, or noindex. Sorting and page size are never indexable.

In vibe-coded stores, filters are often in state without a URL (then there is no indexing problem, but also no long-tail opportunity), or in query parameters that are all crawlable. Both occur; choose deliberately.

## Category pages

- Their own intro or explanatory text, not just a product grid. Put the essentials at the top, and the more extensive explanation and FAQ below the products.
- Crawlable pagination (`?page=2` with real links), no infinite scroll without a fallback.
- Internal links to subcategories and popular filters.

## Product pages

- A unique description, not the supplier text that competitors also use.
- Specifications as an HTML table or list, not only in images or in tabs that load client-side.
- Variants: one URL per product with variants as options, or separate URLs per variant with a canonical to the main product. Choose based on search behavior.
- Reviews rendered server-side if there are any.

## Sold out and removed

- Temporarily sold out: the page stays 200, `availability` set to OutOfStock, show alternatives.
- Permanently gone: 301 to the successor or the most relevant category; 410 if there is nothing relevant.
- Never redirect in bulk to the homepage.

## Structured data

| Page | Schema | Rich result in Google |
|---|---|---|
| Product | `Product` with `Offer` (price, priceCurrency, availability, url), `brand`, `sku`/`gtin`, `image`, optionally `aggregateRating` and `review` | Yes: product snippets and merchant listings. For merchant listings, also shipping and return information (`shippingDetails`, `hasMerchantReturnPolicy`) |
| Category | `BreadcrumbList`, optionally `ItemList` | Breadcrumbs |
| Homepage | `Organization` with return policy at the organization level, `WebSite` | Knowledge panel context |

Use `assets/schema/product.json`. Reviews and ratings only if they are real and visible on the page.

Connect Google Merchant Center where possible; the feed and the schema must show the same price and availability.

## Typical mistakes in vibe-coded stores

- Products and prices fetched client-side from Supabase, the Shopify Storefront API or Stripe.
- The price in the schema differs from the visible price (or is hardcoded in a template).
- All product links as `onClick` on a card.
- Cart and checkout indexable.
- Product photos as huge PNGs.

## GEO

- Product facts in text: dimensions, material, compatibility, use, who it is for.
- Buying guides and comparisons ("which X for Y") that link to categories.
- Clear shipping, return and warranty information in HTML; AI systems include it in recommendations.
