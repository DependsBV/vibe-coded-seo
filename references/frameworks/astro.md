# Astro

Astro renders static HTML without JavaScript by default, which makes it the strongest default choice for content sites, marketing sites and blogs. Problems mainly arise when islands take over too much of the page.

## Rendering

- Static by default (`output: 'static'`). Use server output or hybrid rendering only for routes that really need it.
- Islands: `client:load`, `client:visible`, `client:idle`. Content in a React or Vue island with `client:only` is not in the HTML. Never use `client:only` for substantive content.
- Content in content collections (`src/content/`) with a schema, so that every entry is required to have a title, description and, where relevant, date and author.

## Metadata

One `BaseHead.astro` component in the layout that receives props:
```astro
---
const { title, description, image, canonical = new URL(Astro.url.pathname, Astro.site) } = Astro.props;
---
<title>{title}</title>
<meta name="description" content={description} />
<link rel="canonical" href={canonical} />
<meta property="og:title" content={title} />
<meta property="og:description" content={description} />
<meta property="og:url" content={canonical} />
{image && <meta property="og:image" content={new URL(image, Astro.site)} />}
```
Set `site` in `astro.config.mjs` to the production domain, otherwise canonicals and the sitemap will be wrong.

## Sitemap and robots

- `@astrojs/sitemap` generates the sitemap based on all routes. Filter out drafts and noindex pages with the `filter` option.
- `robots.txt` in `public/`, or as an endpoint (`src/pages/robots.txt.ts`) if it has to differ per environment.

## 404

`src/pages/404.astro`. Most hosts serve it with status 404 for static output; check with `crawl_check.py`.

## i18n

Built-in i18n routing (`i18n` in the config) with prefixes per language. Add hreflang in `BaseHead` based on the available translations of the current page.

## Performance

- `astro:assets` with `<Image />` and `<Picture />` for optimized images.
- A minimal number of islands; check whether interactive components really need client JS.
