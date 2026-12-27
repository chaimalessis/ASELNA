"""Refresh approximate city centers from Wikipedia geotags."""
import json
import urllib.parse
import urllib.request
from pathlib import Path

TITLES = {
    "Tunis": "Tunis", "Monastir": "Monastir, Tunisia", "Sfax": "Sfax",
    "Tozeur": "Tozeur", "Kairouan": "Kairouan", "Nefta": "Nefta, Tunisia",
    "Hammam Lif": "Hammam-Lif", "Soliman": "Soliman, Tunisia",
    "Abbasiya": "El Abbassia, Kerkennah", "Ariana": "Ariana, Tunisia",
    "Bizerte": "Bizerte", "Béja": "Béja", "Ben Arous": "Ben Arous",
    "Gabès": "Gabès", "Gafsa": "Gafsa", "Jendouba": "Jendouba",
    "Kasserine": "Kasserine", "Kébili": "Kebili", "Le Kef": "El Kef",
    "Mahdia": "Mahdia", "Manouba": "Manouba", "Médenine": "Medenine",
    "Nabeul": "Nabeul", "Sidi Bouzid": "Sidi Bouzid", "Siliana": "Siliana",
    "Sousse": "Sousse", "Tataouine": "Tataouine", "Zaghouan": "Zaghouan"
}
params = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "coordinates",
    "titles": "|".join(TITLES.values()), "redirects": 1})
req = urllib.request.Request("https://en.wikipedia.org/w/api.php?" + params,
                             headers={"User-Agent": "TunisianArchive/1.0 educational project"})
with urllib.request.urlopen(req, timeout=25) as response:
    query = json.load(response)["query"]
redirects = {r["from"]: r["to"] for r in query.get("redirects", []) + query.get("normalized", [])}
pages = {p["title"]: p for p in query["pages"].values()}
result = {}
for city, title in TITLES.items():
    for _ in range(5):
        title = redirects.get(title, title)
    coords = pages.get(title, {}).get("coordinates", [])
    if coords:
        result[city] = {"lat": coords[0]["lat"], "lon": coords[0]["lon"],
                        "source": "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"))}
path = Path(__file__).resolve().parent.parent / "backend" / "city_coordinates.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print("Saved coordinates for", len(result), "cities")
