import sqlite3
import json
from contextlib import contextmanager
from pathlib import Path
from .official_sources import SOURCES

DB = Path(__file__).resolve().parent.parent / "data" / "atlas.sqlite3"
DATASET = DB.parent / "aslna_surname_research.json"

@contextmanager
def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()

def initialize():
    with connect() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS surnames (
          id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, arabic TEXT NOT NULL,
          summary TEXT NOT NULL, origin TEXT NOT NULL,
          historical_origin TEXT NOT NULL DEFAULT '',
          tunisian_geographical_origin TEXT NOT NULL DEFAULT '',
          ancestral_origin TEXT NOT NULL DEFAULT '', migration_history TEXT NOT NULL DEFAULT '',
          sources_reliability TEXT NOT NULL DEFAULT '', verification_status TEXT NOT NULL DEFAULT '');
        CREATE TABLE IF NOT EXISTS aliases (
          surname_id INTEGER REFERENCES surnames(id), value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS places (
          surname_id INTEGER REFERENCES surnames(id), value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS claims (
          id INTEGER PRIMARY KEY, surname_id INTEGER REFERENCES surnames(id),
          category TEXT NOT NULL, text TEXT NOT NULL, source TEXT NOT NULL, url TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS source_catalog (
          url TEXT PRIMARY KEY, title TEXT NOT NULL, description TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS record_sources (
          id INTEGER PRIMARY KEY, surname_id INTEGER REFERENCES surnames(id),
          url TEXT NOT NULL, title TEXT NOT NULL, excerpt TEXT NOT NULL, kind TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS app_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        """)
        existing = {row[1] for row in conn.execute("PRAGMA table_info(surnames)")}
        migrations = {
            "historical_origin": "TEXT NOT NULL DEFAULT ''",
            "tunisian_geographical_origin": "TEXT NOT NULL DEFAULT ''",
            "ancestral_origin": "TEXT NOT NULL DEFAULT ''",
            "migration_history": "TEXT NOT NULL DEFAULT ''",
            "sources_reliability": "TEXT NOT NULL DEFAULT ''",
            "verification_status": "TEXT NOT NULL DEFAULT ''",
        }
        for column, declaration in migrations.items():
            if column not in existing:
                conn.execute(f"ALTER TABLE surnames ADD COLUMN {column} {declaration}")
        conn.executemany("INSERT OR IGNORE INTO source_catalog(title,url,description) VALUES(?,?,?)", SOURCES)
        dataset = json.loads(DATASET.read_text(encoding="utf-8"))
        imported_version = conn.execute("SELECT value FROM app_meta WHERE key='surname_dataset_version'").fetchone()
        if not imported_version or imported_version[0] != dataset["version"]:
            conn.execute("DELETE FROM aliases")
            conn.execute("DELETE FROM places")
            conn.execute("DELETE FROM claims")
            conn.execute("DELETE FROM record_sources")
            conn.execute("DELETE FROM surnames")
            for record in dataset["records"]:
                cur = conn.execute("""INSERT INTO surnames(
                    name,arabic,summary,origin,historical_origin,tunisian_geographical_origin,
                    ancestral_origin,migration_history,sources_reliability,verification_status
                    ) VALUES(?,?,?,?,?,?,?,?,?,?)""", (
                    record["name"], record["arabic"], record["summary"], record["origin"],
                    record["historical_origin"], record["tunisian_geographical_origin"],
                    record["ancestral_origin"], record["migration_history"],
                    record["sources_reliability"], record["verification_status"],
                ))
                sid = cur.lastrowid
                conn.executemany("INSERT INTO aliases VALUES(?,?)", [(sid, value) for value in record["aliases"]])
                conn.executemany("INSERT INTO places VALUES(?,?)", [(sid, value) for value in record["places"]])
                conn.executemany("INSERT INTO claims(surname_id,category,text,source,url) VALUES(?,?,?,?,?)",
                                 [(sid, *claim) for claim in record["claims"]])
                conn.executemany("INSERT INTO record_sources(surname_id,url,title,excerpt,kind) VALUES(?,?,?,?,?)",
                                 [(sid, source["url"], source["title"], source["excerpt"], source["kind"])
                                  for source in record["sources"]])
            conn.execute("INSERT OR REPLACE INTO app_meta(key,value) VALUES('surname_dataset_version',?)", (dataset["version"],))

def profile(conn, sid):
    row = conn.execute("SELECT * FROM surnames WHERE id=?", (sid,)).fetchone()
    if not row:
        return None
    result = dict(row)
    for table in ("aliases", "places"):
        result[table] = [r["value"] for r in conn.execute(f"SELECT value FROM {table} WHERE surname_id=?", (sid,))]
    result["claims"] = [dict(r) for r in conn.execute(
        "SELECT category,text,source,url FROM claims WHERE surname_id=? ORDER BY id", (sid,))]
    result["documents"] = [dict(r) for r in conn.execute(
        "SELECT title,url,excerpt,kind FROM record_sources WHERE surname_id=? ORDER BY id", (sid,))]
    return result

def search(conn, query):
    rows = conn.execute("""SELECT DISTINCT s.id FROM surnames s
      LEFT JOIN aliases a ON a.surname_id=s.id LEFT JOIN places p ON p.surname_id=s.id
      WHERE instr(lower(s.name),lower(?)) OR instr(s.arabic,?)
        OR instr(lower(a.value),lower(?)) OR instr(lower(p.value),lower(?))
      ORDER BY s.name""", (query, query, query, query))
    return [profile(conn, r["id"]) for r in rows]
