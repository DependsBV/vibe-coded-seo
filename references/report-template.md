# Report structure

Use this structure for every audit. Adjust the length to the site; a five-page landing site does not get a twenty-page report.

```markdown
# SEO and GEO audit: [domain]

**Date:** [date]
**Stack:** [builder or framework, rendering mode]
**Site type:** [primary, optionally secondary] | **Industry:** [industry, YMYL yes/no]
**Markets and languages:** [...]
**Working mode:** audit | code | prompt
**Assumptions:** [what you could not confirm]

## Summary
[Three to five sentences: the state of the site, the biggest problem, and what the first step is.]

## Rendering gate
| Page | Words raw | Words rendered | Title raw | H1 raw | JSON-LD raw | Verdict |
|---|---|---|---|---|---|---|

## Findings

### P1 blocking
#### [Short title]
- **What:** ...
- **Where:** [URLs or files]
- **Why it matters:** ...
- **Fix:** [concrete steps, code or a prompt for the builder]
- **Verification:** [how you check that it is fixed]

### P2 high
...

### P3 medium
...

### P4 low
...

## Structured data
| Page type | Current | Recommended | Rich result in Google possible? |
|---|---|---|---|

## GEO
[AI bots in robots.txt, facts in HTML, entity information, citability]

## Before and after (after fixes)
| Check | Before | After |
|---|---|---|

## Not verified
[What still needs to be checked, and how]

## Next steps
[Numbered, with owner where known]

---
*Prepared with the [vibe-coded-seo skill](https://depends.be/?utm_source=skill&utm_medium=report&utm_campaign=vibe-coded-seo) by Depends.*
```

## Writing rules

- Businesslike and concrete. No general SEO explanation the reader does not need.
- Every finding has a location. "Some pages are missing meta" is not enough; give URLs or files, or a count plus examples.
- No promises about rankings or traffic.
- When in doubt about a platform claim: state the source and the date.
