"""Gedeelde helpers: HTML ophalen en SEO-signalen extraheren. Alleen standaardbibliotheek."""
import json
import re
import ssl
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

USER_AGENTS = {
    "googlebot": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "gptbot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
    "oai-searchbot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot",
    "claudebot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)",
    "perplexitybot": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "browser": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
}


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(url, ua="googlebot", follow=True, timeout=20):
    """Geeft dict terug: status, url (final), headers, body (str), error."""
    headers = {"User-Agent": USER_AGENTS.get(ua, ua), "Accept": "text/html,application/xhtml+xml,*/*"}
    req = urllib.request.Request(url, headers=headers)
    handlers = [] if follow else [_NoRedirect()]
    opener = urllib.request.build_opener(*handlers, urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    try:
        with opener.open(req, timeout=timeout) as r:
            body = r.read(5_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")
            return {"status": r.status, "url": r.geturl(), "headers": dict(r.headers), "body": body, "error": None}
    except urllib.error.HTTPError as e:
        try:
            body = e.read(2_000_000).decode("utf-8", "replace")
        except Exception:
            body = ""
        return {"status": e.code, "url": url, "headers": dict(e.headers or {}), "body": body, "error": None}
    except Exception as e:  # netwerk, DNS, TLS, time-out
        return {"status": None, "url": url, "headers": {}, "body": "", "error": f"{type(e).__name__}: {e}"}


class _Extractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self._in_title = False
        self.meta = {}
        self.links_rel = []
        self.h1 = []
        self._h1_buf = None
        self.anchors = []
        self.jsonld = []
        self._jsonld_buf = None
        self.text = []
        self._skip_depth = 0
        self.html_lang = None
        self.empty_root = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang")
        if tag == "title":
            self._in_title = True
            self.title = ""
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            self.links_rel.append(a)
        elif tag == "h1":
            self._h1_buf = ""
        elif tag == "a":
            self.anchors.append(a.get("href"))
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._jsonld_buf = ""
        if tag in self.SKIP:
            self._skip_depth += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1" and self._h1_buf is not None:
            self.h1.append(" ".join(self._h1_buf.split()))
            self._h1_buf = None
        elif tag == "script" and self._jsonld_buf is not None:
            self.jsonld.append(self._jsonld_buf)
            self._jsonld_buf = None
        if tag in self.SKIP and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._jsonld_buf is not None:
            self._jsonld_buf += data
            return
        if self._skip_depth:
            return
        if self._h1_buf is not None:
            self._h1_buf += data
        self.text.append(data)


def _jsonld_types(blocks):
    types, errors = [], 0
    for b in blocks:
        try:
            data = json.loads(b)
        except Exception:
            errors += 1
            continue
        stack = [data]
        while stack:
            d = stack.pop()
            if isinstance(d, list):
                stack.extend(d)
            elif isinstance(d, dict):
                t = d.get("@type")
                if t:
                    types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for v in d.values() if isinstance(v, (dict, list)))
    return sorted(set(types)), errors


def extract(html, base_url):
    p = _Extractor()
    try:
        p.feed(html)
    except Exception:
        pass
    text = " ".join(" ".join(p.text).split())
    words = len(re.findall(r"\w{2,}", text))
    host = urlparse(base_url).netloc
    internal, external, empty = set(), set(), 0
    for h in p.anchors:
        if not h or h.startswith(("javascript:", "#", "mailto:", "tel:")):
            empty += 1 if (not h or h.startswith("javascript:")) else 0
            continue
        full = urljoin(base_url, h)
        (internal if urlparse(full).netloc == host else external).add(full.split("#")[0])
    canonical = next((l.get("href") for l in p.links_rel if "canonical" in l.get("rel", "").lower().split()), None)
    hreflang = [(l.get("hreflang"), l.get("href")) for l in p.links_rel
                if "alternate" in l.get("rel", "").lower() and l.get("hreflang")]
    types, jerr = _jsonld_types(p.jsonld)
    empty_root = bool(re.search(r'<div[^>]+id=["\'](root|app|__nuxt|svelte)["\'][^>]*>\s*</div>', html, re.I))
    return {
        "title": (p.title or "").strip() or None,
        "meta_description": p.meta.get("description"),
        "robots_meta": p.meta.get("robots"),
        "canonical": canonical,
        "html_lang": p.html_lang,
        "og_title": p.meta.get("og:title"),
        "og_image": p.meta.get("og:image"),
        "h1": p.h1,
        "word_count": words,
        "internal_links": len(internal),
        "external_links": len(external),
        "anchors_without_href": empty,
        "hreflang": hreflang,
        "jsonld_types": types,
        "jsonld_parse_errors": jerr,
        "empty_root_div": empty_root,
        "generator": p.meta.get("generator"),
        "_internal_link_set": sorted(internal),
    }
