"""Official portals for locating documents. A portal is not itself evidence."""
SOURCES = [
    ("National Archives — Thèkra", "https://search.archives.nat.tn/fr/ANTthekira/",
     "Search archival descriptions by date, person or place."),
    ("National Archives — Open Data", "https://www.archives.nat.tn/fr/open-data/",
     "Access digitized documents made available under applicable rules."),
    ("National Archives — Kiteb", "https://www.archives.nat.tn/fr/kiteb/",
     "Catalogue of books and periodicals."),
    ("National Archives — Copies", "https://www.archives.nat.tn/fr/demande-de-copies-de-documents/",
     "Request copies or extracts where access is permitted."),
    ("National Business Registry", "https://home.registre-entreprises.tn/",
     "Official company services and notices. Some services require authentication or payment."),
]

def official_host(url):
    from urllib.parse import urlparse
    host = (urlparse(url).hostname or "").lower()
    return any(host == domain or host.endswith("." + domain)
               for domain in ("archives.nat.tn", "registre-entreprises.tn"))
