#!/usr/bin/env python3
"""Site-brede technische controles voor één domein.

Controleert: host- en protocolvarianten, robots.txt (incl. AI-bots), sitemap,
een steekproef van sitemap-URL's (status, canonical, noindex), soft 404 en
optioneel de indexeerbaarheid van extra hosts (builder- of preview-domeinen).

Gebruik:
  python crawl_check.py https://www.voorbeeld.be
  python crawl_check.py https://www.voorbeeld.be --sample 20 --hosts mijnsite.lovable.app,mijnsite.vercel.app
  python crawl_check.py https://www.voorbeeld.be --json
"""
import argparse
import json
import os
import random
import re
import string
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urljoin, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_html import extract, fetch  # noqa: E402

AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Bytespider",
           "meta-externalagent"]

results = []


def report(level, check, detail):
    results.append({"level": level, "check": check, "detail": detail})


def norm(u):
    p = urlparse(u)
    return f"{p.scheme}://{p.netloc.lower()}{p.path or '/'}"


def check_variants(base):
    p = urlparse(base)
    host = p.netloc
    bare = host[4:] if host.startswith("www.") else host
    variants = {f"http://{bare}/", f"http://www.{bare}/", f"https://{bare}/", f"https://www.{bare}/"}
    target = norm(base)
    for v in sorted(variants):
        if norm(v) == target:
            continue
        r = fetch(v, follow=False)
        if r["error"]:
            report("INFO", "Hostvariant", f"{v}: niet bereikbaar ({r['error'][:60]})")
            continue
        loc = next((val for k, val in r["headers"].items() if k.lower() == "location"), None)
        if r["status"] in (301, 308):
            final = fetch(v)
            ok = norm(final["url"]) == target
            report("OK" if ok else "WARN", "Hostvariant",
                   f"{v} -> {r['status']} -> {final['url']}" + ("" if ok else " (eindigt niet op de canonieke host)"))
        elif r["status"] in (302, 303, 307):
            report("WARN", "Hostvariant", f"{v} -> tijdelijke redirect {r['status']} naar {loc}; gebruik 301")
        elif r["status"] == 200:
            report("FAIL", "Hostvariant", f"{v} geeft 200 zonder redirect: dubbele host")
        else:
            report("INFO", "Hostvariant", f"{v} -> status {r['status']}")


def parse_robots(body):
    groups, cur, sitemaps = [], None, []
    for line in body.splitlines():
        line = line.split("#")[0].strip()
        if not line or ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        k = k.lower()
        if k == "sitemap":
            sitemaps.append(v)
        elif k == "user-agent":
            if cur is None or cur["rules"]:
                cur = {"agents": [], "rules": []}
                groups.append(cur)
            cur["agents"].append(v.lower())
        elif k in ("disallow", "allow") and cur is not None:
            cur["rules"].append((k, v))
    return groups, sitemaps


def blocked_root(groups, agent):
    agent = agent.lower()
    match = [g for g in groups if agent in g["agents"]] or [g for g in groups if "*" in g["agents"]]
    for g in match:
        dis = any(k == "disallow" and v == "/" for k, v in g["rules"])
        allow_root = any(k == "allow" and v == "/" for k, v in g["rules"])
        if dis and not allow_root:
            return True
    return False


def check_robots(base):
    r = fetch(urljoin(base, "/robots.txt"))
    if r["status"] != 200:
        report("WARN", "robots.txt", f"status {r['status'] or r['error']}")
        return []
    groups, sitemaps = parse_robots(r["body"])
    if blocked_root(groups, "*"):
        report("FAIL", "robots.txt", "Disallow: / voor alle user-agents")
    if blocked_root(groups, "googlebot"):
        report("FAIL", "robots.txt", "Googlebot geblokkeerd")
    blocked = [b for b in AI_BOTS if blocked_root(groups, b)]
    allowed = [b for b in AI_BOTS if b not in blocked]
    report("INFO", "AI-bots", f"geblokkeerd: {', '.join(blocked) or 'geen'} | toegelaten: {', '.join(allowed)}")
    if re.search(r"disallow:\s*/.*\.(js|css)", r["body"], re.I):
        report("WARN", "robots.txt", "JS- of CSS-bestanden lijken geblokkeerd; dat hindert rendering")
    report("OK" if sitemaps else "WARN", "robots.txt", f"sitemap-verwijzingen: {sitemaps or 'geen'}")
    return sitemaps


def read_sitemap(url, depth=0):
    r = fetch(url)
    if r["status"] != 200:
        return None, f"status {r['status'] or r['error']}"
    try:
        root = ET.fromstring(r["body"].encode("utf-8"))
    except ET.ParseError as e:
        return None, f"ongeldige XML: {e}"
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    if root.tag.endswith("sitemapindex"):
        urls = []
        children = [e.text.strip() for e in root.findall(".//s:sitemap/s:loc", ns) if e.text]
        for c in children[:10]:
            if depth < 2:
                sub, _ = read_sitemap(c, depth + 1)
                urls.extend(sub or [])
        return urls, f"sitemap-index met {len(children)} sitemaps"
    locs = [e.text.strip() for e in root.findall(".//s:url/s:loc", ns) if e.text]
    lastmods = [e.text.strip() for e in root.findall(".//s:url/s:lastmod", ns) if e.text]
    if len(lastmods) > 5 and len(set(lastmods)) == 1:
        report("WARN", "Sitemap", f"alle lastmod-waarden identiek ({lastmods[0]}); waarschijnlijk builddatum")
    return locs, None


def check_sitemap(base, sitemaps, sample):
    candidates = sitemaps or [urljoin(base, "/sitemap.xml"), urljoin(base, "/sitemap-index.xml"), urljoin(base, "/sitemap_index.xml")]
    urls, used = None, None
    for c in candidates:
        urls, note = read_sitemap(c)
        if urls is not None:
            used = c
            report("OK" if urls else "WARN", "Sitemap", f"{c}: {len(urls)} URL's" + (f" ({note})" if note else ""))
            break
    if urls is None:
        report("FAIL", "Sitemap", "geen leesbare sitemap gevonden")
        return []
    host = urlparse(base).netloc
    foreign = [u for u in urls if urlparse(u).netloc != host]
    if foreign:
        report("FAIL", "Sitemap", f"{len(foreign)} URL's op andere host, bv. {foreign[0]}")
    picks = random.sample(urls, min(sample, len(urls))) if urls else []
    issues = 0
    for u in picks:
        r = fetch(u, follow=False)
        if r["status"] != 200:
            issues += 1
            report("WARN", "Sitemap-URL", f"{u} -> status {r['status'] or r['error']}")
            continue
        info = extract(r["body"], u)
        xrt = next((v for k, v in r["headers"].items() if k.lower() == "x-robots-tag"), "") or ""
        if "noindex" in (info["robots_meta"] or "").lower() or "noindex" in xrt.lower():
            issues += 1
            report("FAIL", "Sitemap-URL", f"{u} staat in sitemap maar heeft noindex")
        if not info["canonical"]:
            issues += 1
            report("WARN", "Canonical", f"{u} heeft geen canonical in ruwe HTML")
        elif norm(urljoin(u, info["canonical"])) != norm(u):
            issues += 1
            report("WARN", "Canonical", f"{u} canonical -> {info['canonical']}")
        if info["word_count"] < 100:
            issues += 1
            report("WARN", "Ruwe HTML", f"{u} heeft maar {info['word_count']} woorden zonder JS")
    if picks and not issues:
        report("OK", "Sitemap-steekproef", f"{len(picks)} URL's: status 200, self-canonical, indexeerbaar")
    return urls


def check_soft404(base):
    slug = "".join(random.choices(string.ascii_lowercase + string.digits, k=14))
    u = urljoin(base, f"/dit-bestaat-niet-{slug}")
    r = fetch(u)
    if r["status"] == 200:
        report("FAIL", "Soft 404", f"{u} geeft 200; onbestaande URL's moeten 404 of 410 geven")
    elif r["status"] in (404, 410):
        report("OK", "404", f"onbestaande URL geeft {r['status']}")
    else:
        report("WARN", "404", f"onbestaande URL geeft {r['status'] or r['error']}")


def check_trailing_slash(base, urls):
    sample = next((u for u in urls if urlparse(u).path not in ("", "/")), None)
    if not sample:
        return
    alt = sample[:-1] if sample.endswith("/") else sample + "/"
    r = fetch(alt, follow=False)
    if r["status"] == 200:
        info = extract(r["body"], alt)
        canon = info["canonical"] and norm(urljoin(alt, info["canonical"])) == norm(sample)
        report("OK" if canon else "WARN", "Trailing slash",
               f"{alt} geeft 200" + (" met canonical naar de juiste variant" if canon else " zonder redirect of juiste canonical"))
    elif r["status"] in (301, 308):
        report("OK", "Trailing slash", f"{alt} -> {r['status']}")
    else:
        report("INFO", "Trailing slash", f"{alt} -> {r['status'] or r['error']}")


def check_hosts(base, hosts):
    main = urlparse(base).netloc
    for h in hosts:
        h = h.strip()
        if not h:
            continue
        u = h if h.startswith("http") else f"https://{h}/"
        r = fetch(u)
        if r["error"] or r["status"] is None:
            report("INFO", "Extra host", f"{u}: niet bereikbaar")
            continue
        if urlparse(r["url"]).netloc == main:
            report("OK", "Extra host", f"{u} redirect naar {main}")
            continue
        info = extract(r["body"], r["url"])
        xrt = next((v for k, v in r["headers"].items() if k.lower() == "x-robots-tag"), "") or ""
        noindex = "noindex" in (info["robots_meta"] or "").lower() or "noindex" in xrt.lower()
        canon_main = info["canonical"] and urlparse(urljoin(u, info["canonical"])).netloc == main
        if noindex or canon_main:
            report("OK", "Extra host", f"{u}: " + ("noindex" if noindex else f"canonical naar {main}"))
        else:
            report("FAIL", "Extra host", f"{u} is indexeerbaar zonder redirect, noindex of canonical naar {main}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("--sample", type=int, default=10)
    ap.add_argument("--hosts", default="", help="Komma-gescheiden extra hosts (builder- of preview-domeinen)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    base = a.base if a.base.endswith("/") else a.base + "/"

    home = fetch(base)
    if home["error"]:
        print(f"Homepage niet bereikbaar: {home['error']}")
        sys.exit(1)
    report("INFO", "Homepage", f"{base} -> {home['status']} ({home['url']})")
    base = home["url"]

    check_variants(base)
    sitemaps = check_robots(base)
    urls = check_sitemap(base, sitemaps, a.sample)
    check_soft404(base)
    check_trailing_slash(base, urls)
    if a.hosts:
        check_hosts(base, a.hosts.split(","))

    if a.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return
    order = {"FAIL": 0, "WARN": 1, "OK": 2, "INFO": 3}
    for r in sorted(results, key=lambda x: order[x["level"]]):
        print(f"[{r['level']:<4}] {r['check']}: {r['detail']}")
    counts = {k: sum(1 for r in results if r["level"] == k) for k in order}
    print(f"\nSamenvatting: {counts['FAIL']} FAIL, {counts['WARN']} WARN, {counts['OK']} OK")


if __name__ == "__main__":
    main()
