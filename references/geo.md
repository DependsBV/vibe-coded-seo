# GEO: visibility in AI search systems

Applies to every site. GEO builds on technical SEO; it does not replace it. A page that cannot be crawled will not be cited either.

## 1. Reachability for AI bots

- **Raw HTML is the foundation.** Most AI crawlers do not execute JavaScript. The rendering gate in SKILL.md matters even more for GEO than for Google.
- **A deliberate choice in robots.txt.** Distinguish between bots that train and bots that search live and cite. Many providers have separate user agents, for example at OpenAI `GPTBot` (training) and `OAI-SearchBot` (search) plus `ChatGPT-User` (requests by users), at Anthropic `ClaudeBot`, `Claude-SearchBot` and `Claude-User`, and `PerplexityBot`. Google uses `Google-Extended` as a token to control use for Gemini training, separate from Googlebot. Check the current list in the providers' documentation, because it changes.
- **A common choice** for businesses that want to be visible: allow search and user bots, and decide per client about training bots. Ask the user if it is not clear; it is a business choice, not a technical one.
- **Firewall and bot protection.** Cloudflare and similar services sometimes block AI bots by default. Check the settings if the user wants AI visibility but bots do not get access.

## 2. Facts server-side and readable

AI systems cite concrete, verifiable information. Make sure it is in the HTML as text:

- prices or price ranges, packages
- addresses, opening hours, service area
- specifications, dimensions, compatibility
- founding year, number of clients, certifications, team
- terms (delivery, returns, warranty)

Not only in images, PDFs, tooltips or client-side loaded widgets.

## 3. Entity information

Search systems must understand who the brand is and be able to verify that it exists.

- An about page with facts: who, what, where, since when, for whom.
- Team pages or author profiles with expertise.
- Organization schema with `sameAs` to external profiles.
- Consistent name, address and description across the site, Google Business Profile, LinkedIn and directories.

## 4. Content that can be cited

- Answer the core question of the page at the top in one to three sentences, and elaborate afterwards.
- Use clear headings that read as a question or topic.
- Tables and lists for comparisons and specifications.
- Comparison and alternatives pages ("X vs Y", "alternative to X") are often cited in B2B and SaaS.
- Show freshness: a visible last-updated date on content where that matters.
- Cite sources for figures and claims.

## 5. llms.txt

`llms.txt` is a proposal for a markdown file in the root that summarizes a site for language models. There is no evidence that major AI search systems use it systematically. Treat it as optional and cheap: add it if the user wants it, but do not present it as a factor with proven impact.

## 6. Measuring

You do not measure AI visibility in Search Console. After the fixes, recommend a measurement with an AI visibility tool that tracks prompts across multiple AI systems (mentions, citations, share of voice against competitors), and a repeat measurement after a few weeks. Record the baseline before the fixes if that is still possible.
