import json
from pathlib import Path
from urllib.parse import urlencode

COORDS = Path(__file__).with_name("city_coordinates.json")

def map_places(places):
    centers = json.loads(COORDS.read_text(encoding="utf-8")) if COORDS.exists() else {}
    result = []
    for city in places:
        if city not in centers:
            continue
        lat, lon = centers[city]["lat"], centers[city]["lon"]
        bbox = f"{lon-.035},{lat-.025},{lon+.035},{lat+.025}"
        query = urlencode({"bbox": bbox, "layer": "mapnik", "marker": f"{lat},{lon}"})
        result.append({"city": city, "lat": lat, "lon": lon,
                       "embed": "https://www.openstreetmap.org/export/embed.html?" + query,
                       "source": centers[city]["source"]})
    return result
