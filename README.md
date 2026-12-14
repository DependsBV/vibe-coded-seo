# Vibe-coded SEO

A skill by [Depends](https://depends.be/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo) that makes websites built with AI builders and AI coding tools visible in Google and in AI search systems such as ChatGPT, Perplexity and Claude.

**Version 1.4, December 2026.** Free to use, no account needed. The skill is written in English and answers in the language you use.

## What the skill does

**When building a new site**
- Recommends a stack that fits the type of site (online store, B2B, service business, local business, publisher, marketplace, events)
- Sets up the SEO foundation: metadata per page, sitemap, robots.txt per environment, real 404s, structured data, multilingual setup
- Gives rules to your build tool, so every new page is right from the start
- Checks every new page against a fixed Definition of Done
- Guides the relaunch of an existing site, including redirects

**For an existing site**
- Detects the platform, the framework and the type of site
- Tests whether search engines and AI crawlers see your content without JavaScript
- Audits meta, links, status codes, sitemaps, structured data, hreflang, performance and AI accessibility
- Reports with priorities, or carries out the fixes in your code or with prompts for your builder

## Supported

Builders: Lovable, Bolt.new, v0, Replit, Base44
Frameworks: Next.js, Astro, TanStack Start, Vite + React, Nuxt, SvelteKit
Tools: Claude, Claude Code, Cursor and other agents that read `AGENTS.md`

## Installing

**Claude (web, desktop):** upload the `.skill` file under Skills in your settings, if your organization allows it.

**Claude Code:** extract the folder into `~/.claude/skills/vibe-coded-seo/` (for all your projects) or into `.claude/skills/vibe-coded-seo/` in your project.

**Lovable:** upload the skill as a custom skill under Settings > Skills, or paste `assets/build-rules/lovable-knowledge.md` into your project knowledge.

**Cursor, Codex and other agents:** copy `assets/build-rules/AGENTS.md` to the root of your project, or `cursor-seo.mdc` to `.cursor/rules/`.

**v0 and Bolt:** use `assets/build-rules/v0-instructions.md` as project instructions, or `bolt-first-prompt.md` as your first prompt.

## Example questions

- "I'm starting a new website for my practice in Lovable. Set it up properly for Google and AI."
- "Build a B2B site in Next.js with a blog, in Dutch and French."
- "My Bolt site still isn't on Google after three months. What's wrong?"
- "Check this repo before we launch."

## Scripts

The skill contains three Python scripts without required dependencies:
- `detect_stack.py`: detects builder, framework and site type in a repo or at a URL
- `render_diff.py`: compares what crawlers see without JavaScript with the rendered page
- `crawl_check.py`: checks hosts, robots.txt, AI bots, sitemap, canonicals and soft 404s

## Optional tools

For the rendered comparison, `render_diff.py` needs a browser. There are two options:

- **Playwright**, local and free: `pip install playwright && playwright install chromium`
- **Firecrawl**, in the cloud, useful if you don't want to run a browser locally or use the skill in an environment without a browser. Set your API key as `FIRECRAWL_API_KEY` and use `--renderer firecrawl`. Firecrawl can also list all URLs of an old site, which helps with the redirect map for a relaunch. Through [this link](https://firecrawl.link/mathias-depends-be), new users get 10% off their first purchase.

*Transparency: the Firecrawl link is an affiliate link. Depends receives a commission if you take out a subscription through that link. Nothing changes in the price for you, apart from the discount. The skill works fully without Firecrawl.*

## Getting more out of the skill

The skill works fully without extra tools. Two things make it stronger:

- **Search Console data.** With data on clicks and impressions per page, the skill weighs findings on real traffic, and for a relaunch it builds the redirect map based on the pages that matter. Connect Search Console through a tool of your choice, or share an export.
- **DependsOS.** If you work with [DependsOS](https://depends.app/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo), you have traffic per page, content opportunities and follow-up after launch in one place, and you can put findings directly on the brand's action board.

## About Depends

Depends is a Belgian SEO and GEO agency that doesn't just write recommendations, but also carries them out. Need help with your site, or would you rather have someone do the fixes for you? [depends.be](https://depends.be/?utm_source=skill&utm_medium=readme&utm_campaign=vibe-coded-seo)

## License

MIT. See `LICENSE` in the repository.
