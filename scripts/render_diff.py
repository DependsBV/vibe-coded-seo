#!/usr/bin/env python3
"""Rendering gate: compares what a crawler sees without JavaScript with the rendered page.

Usage:
  python render_diff.py https://example.com/ https://example.com/product/x
  python render_diff.py https://example.com --ua gptbot
  python render_diff.py https://example.com --no-render --json

Rendered comparison (--renderer):
  auto        Playwright if installed, otherwise Firecrawl if
              FIRECRAWL_API_KEY is set, otherwise raw HTML only (default)
  playwright  local (pip install playwright && playwright install chromium)
  firecrawl   through the Firecrawl API; set FIRECRAWL_API_KEY as an environment variable
Without a renderer the script only shows the raw HTML, which is usually enough for the gate.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_html import USER_AGENTS, extract, fetch  # noqa: E402

FIRECRAWL_ENDPOINT = os.environ.get("FIRECRAWL_API_URL", "https://api.firecrawl.dev/v2/scrape")


def render_firecrawl(url, timeout=90):
    key = os.environ.get("FIRECRAWL_API_KEY")
    if not key:
        return None, "FIRECRAWL_API_KEY not set"
    payload = json.dumps({"url": url, "formats": ["rawHtml"], "maxAge": 0}).encode()
    req = urllib.request.Request(FIRECRAWL_ENDPOINT, data=payload, method="POST", headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return None, f"Firecrawl HTTP {e.code}: {e.read(300).decode('utf-8', 'replace')}"
    except Exception as e:
        return None, f"Firecrawl: {type(e).__name__}: {e}"
    html = (data.get("data") or {}).get("rawHtml") or (data.get("data") or {}).get("html")
    if not html:
        return None, f"Firecrawl returned no HTML: {str(data)[:200]}"
    return html, None


def render(url, renderer="auto"):
    if renderer == "firecrawl":
        return render_firecrawl(url)
    html, err = render_playwright(url)
    if html or renderer == "playwright":
        return html, err
    if os.environ.get("FIRECRAWL_API_KEY"):
        return render_firecrawl(url)
    return None, f"{err}; no FIRECRAWL_API_KEY as a fallback"


def render_playwright(url, timeout_ms=30000):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None, "Playwright not installed"
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            page = b.new_page(user_agent=USER_AGENTS["browser"])
            page.goto(url, wait_until="networkidle", timeout=timeout_ms)
            html = page.content()
            b.close()
            return html, None
    except Exception as e:
        return None, f"{type(e).__name__}: {e}"


def verdict(raw, rendered):
    if raw["word_count"] < 100 and (rendered is None or rendered["word_count"] > 200 or raw["empty_root_div"]):
        return "FAILED", "Raw HTML is (nearly) empty; content depends on JavaScript."
    if rendered is None:
        if not raw["title"] or not raw["h1"]:
            return "PARTIAL", "Title or H1 missing in raw HTML (no rendered comparison available)."
        return "LIKELY OK", "Content present in raw HTML; no rendered comparison done."
    issues = []
    if rendered["word_count"] and raw["word_count"] < 0.7 * rendered["word_count"]:
        issues.append(f"only {raw['word_count']}/{rendered['word_count']} words in raw HTML")
    for key, label in (("title", "title"), ("meta_description", "meta description"), ("canonical", "canonical")):
        if rendered[key] and raw[key] != rendered[key]:
            issues.append(f"{label} differs or is missing in raw HTML")
    if rendered["h1"] and not raw["h1"]:
        issues.append("H1 missing in raw HTML")
    missing_ld = set(rendered["jsonld_types"]) - set(raw["jsonld_types"])
    if missing_ld:
        issues.append(f"JSON-LD client-side only: {', '.join(sorted(missing_ld))}")
    if rendered["internal_links"] and raw["internal_links"] < 0.7 * rendered["internal_links"]:
        issues.append(f"internal links raw {raw['internal_links']} vs rendered {rendered['internal_links']}")
    if issues:
        return "PARTIAL", "; ".join(issues)
    return "PASSED", "Raw and rendered HTML match on the core signals."


FIELDS = ["status", "word_count", "title", "meta_description", "canonical", "robots_meta", "x_robots_tag",
          "html_lang", "h1", "internal_links", "anchors_without_href", "hreflang", "jsonld_types",
          "jsonld_parse_errors", "og_title", "og_image", "empty_root_div", "generator"]


def analyse(url, ua, do_render, renderer="auto"):
    r = fetch(url, ua=ua)
    if r["error"]:
        return {"url": url, "error": r["error"]}
    raw = extract(r["body"], r["url"])
    raw["status"] = r["status"]
    raw["x_robots_tag"] = next((v for k, v in r["headers"].items() if k.lower() == "x-robots-tag"), None)
    raw["final_url"] = r["url"]
    rendered, rerr = (None, "skipped")
    if do_render:
        html, rerr = render(url, renderer)
        if html:
            rendered = extract(html, r["url"])
    v, why = verdict(raw, rendered)
    out = {"url": url, "final_url": r["url"], "user_agent": ua, "verdict": v, "reason": why,
           "raw": {k: raw.get(k) for k in FIELDS}}
    if rendered:
        out["rendered"] = {k: rendered.get(k) for k in FIELDS if k not in ("status", "x_robots_tag")}
    else:
        out["render_note"] = rerr
    return out


def show(res):
    print("=" * 78)
    print(res["url"])
    if res.get("error"):
        print(f"  ERROR: {res['error']}")
        return
    if res["final_url"] != res["url"]:
        print(f"  -> redirected to {res['final_url']}")
    print(f"  Verdict: {res['verdict']}  ({res['reason']})")
    raw, ren = res["raw"], res.get("rendered")
    print(f"  {'field':<22}{'raw (' + res['user_agent'] + ')':<30}{'rendered' if ren else ''}")
    for k in FIELDS:
        if ren is None and k not in raw:
            continue
        a = raw.get(k)
        b = ren.get(k) if ren and k in ren else ""
        fmt = lambda x: (str(x)[:27] + "...") if x is not None and len(str(x)) > 30 else str(x)
        print(f"  {k:<22}{fmt(a):<30}{fmt(b) if ren else ''}")
    if not ren:
        print(f"  (rendered: {res.get('render_note')})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--ua", default="googlebot", help="googlebot, gptbot, oai-searchbot, claudebot, perplexitybot, browser or a custom string")
    ap.add_argument("--no-render", action="store_true", help="Skip the Playwright comparison")
    ap.add_argument("--renderer", choices=["auto", "playwright", "firecrawl"], default="auto")
    ap.add_argument("--json", action="store_true", help="Output as JSON")
    a = ap.parse_args()
    results = [analyse(u, a.ua, not a.no_render, a.renderer) for u in a.urls]
    if a.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            show(r)


if __name__ == "__main__":
    main()
