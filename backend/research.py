"""On-demand public Wikipedia research for names already in the archive."""
import functools
import json
import urllib.error
import urllib.parse
import urllib.request
import html
import re
import xml.etree.ElementTree as ET

@functools.lru_cache(maxsize=64)
def search_web(name, spelling=""):
    """Read public search-feed previews. Links remain candidates for review."""
    terms = " ".join(part for part in (spelling or name, "surname Tunisia") if part)
    url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": terms, "format": "rss"})
    req = urllib.request.Request(url, headers={"User-Agent": "TunisianArchive/1.0 educational research"})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            root = ET.fromstring(response.read(1_000_000))
        results = []
        for item in root.findall(".//item")[:5]:
            target = item.findtext("link", "")
            text = html.unescape(re.sub(r"<[^>]+>", "", item.findtext("description", "")))
            if urllib.parse.urlparse(target).scheme in ("http", "https") and text.strip():
                results.append({"title": html.unescape(item.findtext("title", ""))[:200],
                                "text": text[:1000], "url": target, "kind": "search preview"})
        return results
    except (urllib.error.URLError, TimeoutError, ET.ParseError, ValueError):
        return []

@functools.lru_cache(maxsize=64)
def find_articles(name):
    params = urllib.parse.urlencode({
        "action": "query", "format": "json", "formatversion": 2,
        "generator": "search", "gsrsearch": '"' + name + '" Tunisia',
        "gsrnamespace": 0, "gsrlimit": 3, "prop": "extracts|info",
        "exintro": 1, "explaintext": 1, "exchars": 1000, "exlimit": 3,
        "inprop": "url",
    })
    req = urllib.request.Request("https://en.wikipedia.org/w/api.php?" + params,
        headers={"User-Agent": "TunisianArchive/1.0 educational research"})
    try:
        with urllib.request.urlopen(req, timeout=25) as response:
            data = json.load(response)
        if "error" in data:
            raise RuntimeError("Wikipedia search is temporarily unavailable.")
        return [{"title": p["title"], "text": p.get("extract", "")[:1000],
                 "url": p.get("fullurl", "")}
                for p in data.get("query", {}).get("pages", [])
                if p.get("extract") and p.get("fullurl", "").startswith("https://en.wikipedia.org/")]
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError):
        raise RuntimeError("Could not reach Wikipedia. Try again later.") from None
