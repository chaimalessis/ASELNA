"""Fetch city lead images and their Wikimedia Commons attribution."""
import concurrent.futures
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "frontend"
OUT = ROOT / "photos"
OUT.mkdir(exist_ok=True)
NAMES = ["Tunis", "Ariana", "Ben Arous", "Manouba", "Nabeul", "Zaghouan",
         "Bizerte", "Béja", "Jendouba", "Le Kef", "Siliana", "Sousse",
         "Monastir", "Mahdia", "Sfax", "Kairouan", "Kasserine", "Sidi Bouzid",
         "Gabès", "Médenine", "Tataouine", "Gafsa", "Tozeur", "Kebili"]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "TunisianArchive/1.0 educational project"})
    with urllib.request.urlopen(req, timeout=18) as response:
        return response.read()

def api(base, **params):
    return json.loads(get(base + "?" + urllib.parse.urlencode({"format": "json", **params})))

def clean(s):
    return re.sub(r"<[^>]*>", "", s or "").strip()

TITLES = {"Ariana": "Ariana (Tunisia)", "Le Kef": "El Kef", "Kébili": "Kebili",
          "Manouba": "Manouba", "Médenine": "Medenine", "Monastir": "Ribat of Monastir",
          "Kairouan": "Great Mosque of Kairouan"}
pages = api("https://en.wikipedia.org/w/api.php", action="query", prop="pageimages",
            titles="|".join(TITLES.get(n, n) for n in NAMES),
            redirects=1, pithumbsize=1000, pilicense="free")
bytitle = {p["title"]: p for p in pages["query"]["pages"].values()}
redirects = {r["from"]: r["to"] for r in pages["query"].get("redirects", [])}
def city_page(name):
    title = TITLES.get(name, name)
    return bytitle.get(redirects.get(title, title), {})
files = [p["pageimage"] for p in bytitle.values() if "pageimage" in p]
meta = api("https://commons.wikimedia.org/w/api.php", action="query",
           titles="|".join("File:" + f for f in files), prop="imageinfo",
           iiprop="url|extmetadata", iiurlwidth=1000)
info = {}
for page in meta.get("query", {}).get("pages", {}).values():
    if page.get("imageinfo"):
        info[page["title"].removeprefix("File:").replace("_", " ")] = page["imageinfo"][0]

def fetch(name):
    page = city_page(name)
    file = page.get("pageimage", "").replace("_", " ")
    item = info.get(file)
    if not item:
        return None
    ext = item.get("extmetadata", {})
    license_name = clean(ext.get("LicenseShortName", {}).get("value"))
    if not (license_name.startswith("CC BY") or license_name in ("Public domain", "CC0", "CC0 1.0")):
        return None
    url = item.get("thumburl", item["url"])
    suffix = Path(urllib.parse.urlparse(url).path).suffix.lower()
    if suffix not in (".jpg", ".jpeg", ".png", ".webp"):
        return None
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    filename = slug + suffix
    target = OUT / filename
    if not target.exists():
        try:
            data = get(url)
        except urllib.error.HTTPError:
            data = get(item["url"])
        target.write_bytes(data)
    return {"city": name, "file": filename, "source": item["descriptionurl"],
            "author": clean(ext.get("Artist", {}).get("value")) or "See source",
            "license": license_name, "licenseUrl": clean(ext.get("LicenseUrl", {}).get("value"))}

def safe(name):
    try:
        return fetch(name)
    except Exception as e:
        print(name, type(e).__name__, flush=True)
        return None

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    results = [r for r in pool.map(safe, NAMES) if r]
(ROOT / "photos.json").write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
print("Downloaded", len(results), "photos", flush=True)
