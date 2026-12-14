# Publisher and content

News sites, magazines, blogs, knowledge platforms, content-driven brand sites.

## Priorities

1. Articles fully in raw HTML, with author and dates
2. Taxonomy (categories, tags) without duplicates and thin pages
3. Internal linking between articles and to hub pages
4. Performance despite ads and embeds
5. Freshness and maintenance of older content

## Articles

- A descriptive H1, an intro that answers the core question.
- A visible author with a link to the author page.
- A visible publication and update date. Only change `dateModified` for a substantive update, not on every build.
- Source attribution for numbers and quotes.
- A table of contents for long articles, with anchors.

## Taxonomy

- Category pages as hubs with their own intro, not just a list.
- Tags with fewer than a handful of articles: noindex or merge.
- No duplicate paths to the same article (`/blog/slug` and `/category/slug`). One canonical URL.
- Crawlable pagination on archive pages.

## Author pages

Name, photo, job title, expertise, links to profiles, a list of articles. Important for E-E-A-T, especially for YMYL topics.

## Feeds and sitemaps

- An RSS or Atom feed.
- A sitemap per content type; a news sitemap for news publishers that want to appear in Google News (only articles from the last two days).

## Structured data

| Page | Schema | Rich result in Google |
|---|---|---|
| Article | `Article`, `NewsArticle` or `BlogPosting` with headline, image, datePublished, dateModified, author (`Person` with url) and publisher | Yes, enhanced display in Top Stories and Discover context |
| Author | `Person` (or `ProfilePage`) | Context |
| Category | `BreadcrumbList`, `CollectionPage` | Breadcrumbs |
| FAQ block | `FAQPage` | Heavily restricted; mainly context |

Use `assets/schema/article.json`.

## Typical mistakes

- Blog content loaded client-side from a headless CMS or Supabase.
- Markdown that is only converted to HTML in the browser.
- All articles with the same build date as `dateModified`.
- Images without dimensions, causing CLS.
- Infinite scroll on the archive without paginated URLs.

## GEO

- Start every article with a direct answer.
- Original data, research and quotes from experts increase the chance of being cited.
- Keep evergreen articles up to date and show it with an update date and a short change note.
