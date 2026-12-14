#!/usr/bin/env python3
"""Detecteert builder, framework, renderingvermoeden en sitetype-signalen.

Gebruik:
  python detect_stack.py <pad-naar-repo>
  python detect_stack.py --url https://voorbeeld.be
  python detect_stack.py <pad> --json

De output is een vermoeden. Bevestig het met wat je in de code of HTML ziet.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

IGNORE_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".output", ".svelte-kit",
               ".astro", ".vercel", ".netlify", "coverage", ".turbo", ".cache", "public"}
CODE_EXT = (".ts", ".tsx", ".js", ".jsx", ".astro", ".vue", ".svelte", ".mdx", ".md", ".html", ".py")

FRAMEWORKS = [  # (naam, package-sleutels, configbestanden, rendering)
    ("TanStack Start", ["@tanstack/react-start", "@tanstack/start"], ["app.config.ts"], "SSR (standaard), per route instelbaar"),
    ("Next.js", ["next"], ["next.config.js", "next.config.mjs", "next.config.ts"], "SSR/SSG (standaard); controleer 'use client'"),
    ("Astro", ["astro"], ["astro.config.mjs", "astro.config.ts"], "Statisch (standaard); controleer client:only"),
    ("Nuxt", ["nuxt"], ["nuxt.config.ts", "nuxt.config.js"], "SSR (standaard)"),
    ("SvelteKit", ["@sveltejs/kit"], ["svelte.config.js"], "SSR (standaard)"),
    ("Remix / React Router framework", ["@remix-run/react", "@react-router/dev"], ["remix.config.js", "react-router.config.ts"], "SSR (standaard)"),
    ("Gatsby", ["gatsby"], ["gatsby-config.js", "gatsby-config.ts"], "SSG"),
    ("Vite + React SPA", ["vite"], ["vite.config.ts", "vite.config.js"], "Client-side rendering (CSR) tenzij prerendering"),
    ("Create React App", ["react-scripts"], [], "Client-side rendering (CSR)"),
]

BUILDER_MARKERS = [
    ("Lovable", lambda pkg, files: "lovable-tagger" in pkg or any(f.startswith(".lovable") for f in files)),
    ("Bolt.new", lambda pkg, files: ".bolt" in files),
    ("Replit", lambda pkg, files: ".replit" in files or "replit.nix" in files),
    ("Base44", lambda pkg, files: any(k.startswith("@base44/") for k in pkg)),
    ("v0 (vermoedelijk)", lambda pkg, files: "components.json" in files and "next" in pkg and "v0" in json.dumps(pkg).lower()),
]

TYPE_SIGNALS = {
    "E-commerce": [r"\bcart\b", r"checkout", r"add.?to.?cart", r"winkelmand", r"@stripe/", r"shopify", r"snipcart", r"medusa", r"\bsku\b", r"/products?/"],
    "B2B / SaaS": [r"pricing", r"book.?a.?demo", r"free.?trial", r"/dashboard", r"/signup", r"integrations?", r"\bplans?\b", r"subscription"],
    "Leadgen / dienstverlener": [r"contact.?form", r"offerte", r"quote", r"/diensten", r"/services", r"/cases?", r"get.?in.?touch", r"afspraak"],
    "Lokale business": [r"opening.?hours", r"openingsuren", r"openingstijden", r"google\.com/maps", r"maps\.googleapis", r"leaflet", r"vestiging", r"/locations?"],
    "Publisher / content": [r"/blog", r"/news", r"/nieuws", r"/articles?", r"\bauthor\b", r"datePublished", r"reading.?time", r"rss"],
    "Marketplace / directory": [r"listings?", r"/vacatures", r"/jobs", r"vendors?", r"marketplace", r"directory", r"/profiles?"],
    "Events": [r"tickets?", r"line.?up", r"agenda", r"/events?", r"speakers?", r"exhibitors?", r"standhouders"],
}


def walk(root, limit=4000):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in IGNORE_DIRS]
        for f in fns:
            out.append(os.path.relpath(os.path.join(dp, f), root))
            if len(out) >= limit:
                return out
    return out


def detect_repo(root):
    pkg_path = os.path.join(root, "package.json")
    pkg = {}
    if os.path.exists(pkg_path):
        try:
            data = json.load(open(pkg_path, encoding="utf-8"))
            pkg = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
        except Exception:
            pass
    top = set(os.listdir(root))
    files = walk(root)

    builders = [n for n, fn in BUILDER_MARKERS if fn(pkg, top)]
    fw = None
    for name, keys, cfgs, rendering in FRAMEWORKS:
        if any(k in pkg for k in keys) or any(c in top for c in cfgs):
            fw = (name, rendering)
            break
    if fw is None and os.path.exists(os.path.join(root, "requirements.txt")):
        req = open(os.path.join(root, "requirements.txt"), encoding="utf-8", errors="ignore").read().lower()
        for n in ("django", "flask", "fastapi"):
            if n in req:
                fw = (n.capitalize(), "Server-side templates of API; controleer de frontend")

    notes = []
    use_client_pages = [f for f in files if re.search(r"(^|/)(page|layout)\.(t|j)sx$", f)
                        and re.search(r"^\s*['\"]use client['\"]", _head(os.path.join(root, f), 500), re.M)]
    if use_client_pages:
        notes.append(f"'use client' op {len(use_client_pages)} page/layout-bestanden, bv. {use_client_pages[0]}")
    if fw and fw[0] == "Vite + React SPA":
        idx = os.path.join(root, "index.html")
        if os.path.exists(idx) and re.search(r'id=["\']root["\']', open(idx, encoding="utf-8", errors="ignore").read()):
            notes.append("index.html met <div id=\"root\">: klassieke SPA-shell")
        if any(k in pkg for k in ("react-helmet", "react-helmet-async")):
            notes.append("react-helmet(-async) gevonden: meta wordt client-side gezet")
        if "react-snap" in pkg or "vite-react-ssg" in pkg or "vite-plugin-prerender" in pkg:
            notes.append("prerender-tooling gevonden in dependencies")
    if any(re.search(r"HashRouter|createHashRouter", _head(os.path.join(root, f), 20000))
           for f in files if f.endswith((".tsx", ".jsx", ".ts", ".js"))):
        notes.append("HashRouter gevonden: URL's met # zijn niet indexeerbaar")
    sitemap_files = [f for f in files if re.search(r"sitemap", f, re.I)]
    notes.append(f"sitemap-bestanden of -routes: {sitemap_files[:5] or 'geen gevonden'}")
    robots_files = [f for f in files if re.search(r"robots", f, re.I)]
    notes.append(f"robots-bestanden of -routes: {robots_files[:5] or 'geen gevonden (kijk ook in public/)'}")
    if os.path.exists(os.path.join(root, "public", "robots.txt")):
        notes.append("public/robots.txt aanwezig")
    if os.path.exists(os.path.join(root, "public", "sitemap.xml")):
        notes.append("public/sitemap.xml aanwezig: statisch, controleer of die meegroeit")
    for host_cfg in ("vercel.json", "netlify.toml", "_redirects", "public/_redirects", "wrangler.toml"):
        if os.path.exists(os.path.join(root, host_cfg)):
            notes.append(f"hostingconfig: {host_cfg}")
            if "redirects" in host_cfg:
                txt = open(os.path.join(root, host_cfg), encoding="utf-8", errors="ignore").read()
                if re.search(r"/\*\s+/index\.html\s+200", txt):
                    notes.append("SPA-fallback '/* /index.html 200' gevonden: risico op soft 404's")

    corpus = " ".join(files).lower()
    sample_text = ""
    for f in files:
        if f.endswith(CODE_EXT) and len(sample_text) < 2_000_000:
            sample_text += _head(os.path.join(root, f), 30000).lower() + " "
    types = score_types(corpus + " " + sample_text)
    routes = sorted({_route(f) for f in files if _route(f)})[:60]

    return {
        "mode": "repo",
        "builders": builders or ["geen builder-markers gevonden"],
        "framework": fw[0] if fw else "onbekend",
        "rendering_guess": fw[1] if fw else "onbekend",
        "notes": notes,
        "site_type_signals": types,
        "routes_sample": routes,
        "dependencies_of_interest": sorted(k for k in pkg if re.search(
            r"helmet|seo|sitemap|next-intl|i18n|stripe|shopify|supabase|framer-motion|lucide|prerender|contentlayer|sanity|contentful|strapi|payload", k)),
    }


def _head(path, n=4000):
    try:
        with open(path, encoding="utf-8", errors="ignore") as fh:
            return fh.read(n)
    except Exception:
        return ""


def _route(f):
    f = f.replace("\\", "/")
    m = re.match(r"(?:src/)?(?:app|pages|routes)/(.+)", f)
    if not m:
        return None
    r = m.group(1)
    r = re.sub(r"(^|/)(page|index|\+page(\.server)?|route|layout|\+layout)\.[a-z]+$", "", r)
    r = re.sub(r"\.(tsx|jsx|ts|js|astro|vue|svelte|md|mdx)$", "", r)
    if r.startswith(("api/", "_")) or "components" in r:
        return None
    return "/" + r


def score_types(text):
    scores = {}
    for t, pats in TYPE_SIGNALS.items():
        hits = [p for p in pats if re.search(p, text)]
        if hits:
            scores[t] = {"score": len(hits), "signals": hits}
    return dict(sorted(scores.items(), key=lambda kv: -kv[1]["score"]))


def detect_url(url):
    from seo_html import extract, fetch
    r = fetch(url, ua="browser")
    if r["error"]:
        return {"mode": "url", "error": r["error"]}
    html, h = r["body"], {k.lower(): v for k, v in r["headers"].items()}
    sig = []
    checks = [
        ("Next.js", r"/_next/|__NEXT_DATA__|self\.__next_f"),
        ("Nuxt", r"/_nuxt/|__NUXT__|window\.__nuxt"),
        ("Astro", r"astro-island|/_astro/|data-astro-cid"),
        ("SvelteKit", r"/_app/immutable|__sveltekit"),
        ("TanStack Start / Router", r"__TSR|tsr-|\$_TSR"),
        ("Gatsby", r"___gatsby|/page-data/"),
        ("Vite (SPA-bundle)", r'type="module"[^>]+src="/assets/index-[\w-]+\.js'),
        ("Webflow", r"webflow\.com|data-wf-page"),
        ("Framer", r"framerusercontent|data-framer"),
        ("WordPress", r"wp-content|wp-includes"),
        ("Shopify", r"cdn\.shopify\.com|Shopify\.theme"),
    ]
    for name, pat in checks:
        if re.search(pat, html):
            sig.append(name)
    host = r["url"]
    for b, pat in (("Lovable", r"lovable\.app|lovable\.dev|gptengineer"), ("Bolt", r"bolt\.new|stackblitz"),
                   ("Replit", r"replit\.(app|dev)|repl\.co"), ("Base44", r"base44"), ("Vercel/v0", r"vercel\.app")):
        if re.search(pat, html + host, re.I):
            sig.append(f"builder/host-hint: {b}")
    server = h.get("server", "") + " " + h.get("x-powered-by", "") + " " + h.get("x-vercel-id", "")
    info = extract(html, r["url"])
    rendering = "CSR waarschijnlijk (lege shell)" if info["empty_root_div"] or info["word_count"] < 100 else "content aanwezig in HTML (SSR/SSG of prerender)"
    return {
        "mode": "url",
        "final_url": r["url"],
        "status": r["status"],
        "framework_signals": sig or ["geen duidelijke signalen"],
        "server_headers": server.strip() or None,
        "generator": info["generator"],
        "rendering_guess": rendering,
        "raw_word_count": info["word_count"],
        "site_type_signals": score_types(html.lower()),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", nargs="?")
    ap.add_argument("--url")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not a.path and not a.url:
        ap.error("geef een pad of --url")
    res = detect_url(a.url) if a.url else detect_repo(a.path)
    if a.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return
    for k, v in res.items():
        if isinstance(v, dict):
            print(f"{k}:")
            for kk, vv in v.items():
                print(f"  - {kk}: {vv}")
        elif isinstance(v, list):
            print(f"{k}:")
            for x in v:
                print(f"  - {x}")
        else:
            print(f"{k}: {v}")


if __name__ == "__main__":
    main()
