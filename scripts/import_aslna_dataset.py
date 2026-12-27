"""Convert the supplied ASLNA workbook into the archive's portable JSON dataset."""
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath

PROJECT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = Path.home() / "Downloads" / "ASLNA_10_Surname_Research_Dataset (1).xlsx"
OUTPUT = PROJECT / "data" / "aslna_surname_research.json"
NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def worksheet_rows(book, sheet_name):
    workbook = ET.fromstring(book.read("xl/workbook.xml"))
    rels = ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
    targets = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels}
    shared = []
    if "xl/sharedStrings.xml" in book.namelist():
        root = ET.fromstring(book.read("xl/sharedStrings.xml"))
        shared = ["".join(t.text or "" for t in si.findall(".//m:t", NS)) for si in root.findall("m:si", NS)]
    sheet = next(s for s in workbook.findall("m:sheets/m:sheet", NS) if s.attrib["name"] == sheet_name)
    target = targets[sheet.attrib["{" + NS["r"] + "}id"]]
    sheet_path = str(PurePosixPath("xl") / target) if not target.startswith("/") else target.lstrip("/")
    root = ET.fromstring(book.read(sheet_path))
    output = []
    for row in root.findall(".//m:sheetData/m:row", NS):
        values = {}
        for cell in row.findall("m:c", NS):
            ref = cell.attrib["r"]
            column = re.match(r"[A-Z]+", ref).group()
            value = cell.find("m:v", NS)
            inline = cell.find("m:is", NS)
            text = value.text if value is not None else ""
            if cell.attrib.get("t") == "s" and text:
                text = shared[int(text)]
            elif cell.attrib.get("t") == "inlineStr" and inline is not None:
                text = "".join(t.text or "" for t in inline.findall(".//m:t", NS))
            values[column] = text.strip()
        output.append(values)
    return output


def aliases_from(text):
    values, part, depth = [], [], 0
    for char in text:
        if char == "(": depth += 1
        if char == ")": depth = max(0, depth - 1)
        if char == ";" and depth == 0:
            values.append("".join(part).strip())
            part = []
        else:
            part.append(char)
    values.append("".join(part).strip())
    return [re.sub(r"\s*\([^)]*\)\s*$", "", value).strip() for value in values if value]


def urls_from(text):
    return re.findall(r"https?://[^\s;]+", text)


def places_from(text):
    # Only retain explicit governorate/city names from the workbook's place field.
    names = ["Ariana", "Béja", "Ben Arous", "Bizerte", "Gabès", "Gafsa", "Jendouba", "Kairouan",
             "Kasserine", "Kébili", "Le Kef", "Mahdia", "Manouba", "Médenine", "Monastir", "Nabeul",
             "Sfax", "Sidi Bouzid", "Siliana", "Sousse", "Tataouine", "Tozeur", "Tunis", "Zaghouan"]
    found = []
    for name in names:
        if re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", text, re.IGNORECASE):
            found.append(name)
    return found


def build(input_path):
    with zipfile.ZipFile(input_path) as book:
        data_rows = worksheet_rows(book, "Surname dataset")
        source_rows = worksheet_rows(book, "Sources & evidence")
    headers = data_rows[0]
    source_headers = source_rows[0]
    records = []
    for row in data_rows[1:]:
        fields = {headers[col]: row.get(col, "") for col in "ABCDEFGHIJ"}
        name = fields["Latin name"]
        if not name:
            continue
        sources = []
        for source_row in source_rows[1:]:
            source = {source_headers[col]: source_row.get(col, "") for col in "ABCDE"}
            if source["Surname"].casefold() != name.casefold():
                continue
            urls = urls_from(source["URL / access"])
            if not urls:
                urls = [""]
            for url in urls:
                sources.append({
                    "title": source["Source / reference"],
                    "kind": source["Source type"],
                    "url": url,
                    "excerpt": source["What it supports / limitation"],
                })
        records.append({
            "name": name,
            "arabic": fields["Arabic name"],
            "aliases": aliases_from(fields["Alternative spellings"]),
            "summary": fields["Verification status"],
            "origin": fields["Meaning & linguistic origin"],
            "historical_origin": fields["Historical origin"],
            "tunisian_geographical_origin": fields["Tunisian geographical origin"],
            "ancestral_origin": fields["Ancestral origin before Tunisia"],
            "migration_history": fields["Migration history"],
            "sources_reliability": fields["Sources & reliability"],
            "verification_status": fields["Verification status"],
            "places": places_from(fields["Tunisian geographical origin"]),
            "claims": [
                ("family" if source["kind"].casefold().startswith("family") else "history",
                 source["excerpt"], source["title"], source["url"])
                for source in sources
            ],
            "sources": sources,
        })
    OUTPUT.write_text(json.dumps({"version": "aslna-10-v1", "records": records}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Imported {len(records)} surname rows and {sum(len(r['sources']) for r in records)} source entries to {OUTPUT}")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT)
