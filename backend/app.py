import json
import mimetypes
import os
import ssl
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from .database import connect, initialize, profile, search
from .llm import answer
from . import llm
from .maps import map_places
from .research import find_articles
from .discovery import draft_record, save_record

WEB = Path(__file__).resolve().parent.parent / "frontend"

def connection_error(error):
    reason = getattr(error, "reason", error)
    if isinstance(reason, ssl.SSLError):
        return "TLS certificate verification failed. Check your system certificates or proxy."
    if isinstance(reason, socket.gaierror):
        return "DNS lookup failed for api.openai.com."
    if isinstance(reason, (TimeoutError, socket.timeout)):
        return "The OpenAI connection timed out. Check your network or proxy."
    return "OpenAI connection failed (" + type(reason).__name__ + "). Check your network or proxy."

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, obj):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/api/source-catalog":
            with connect() as conn:
                items = [dict(r) for r in conn.execute("SELECT title,url,description FROM source_catalog ORDER BY rowid")]
            return self.send_json(200, {"items": items})
        if url.path == "/api/research":
            sid = parse_qs(url.query).get("id", [""])[0]
            if not sid.isdigit() or len(sid) > 9:
                return self.send_json(400, {"error": "Invalid record ID"})
            with connect() as conn:
                item = profile(conn, int(sid))
            if not item:
                return self.send_json(404, {"error": "Record not found"})
            try:
                return self.send_json(200, {"articles": find_articles(item["name"])})
            except RuntimeError as error:
                return self.send_json(502, {"error": str(error)})
        if url.path == "/api/map":
            sid = parse_qs(url.query).get("id", [""])[0]
            if not sid.isdigit() or len(sid) > 9:
                return self.send_json(400, {"error": "Invalid record ID"})
            with connect() as conn:
                item = profile(conn, int(sid))
            if not item:
                return self.send_json(404, {"error": "Record not found"})
            return self.send_json(200, {"places": map_places(item["places"])})
        if url.path == "/api/ai-status":
            return self.send_json(200, {"configured": bool(os.environ.get("OPENAI_API_KEY")), "provider": llm.PROVIDER})
        if url.path == "/api/connectivity":
            try:
                with urlopen("https://api.openai.com/v1/models", timeout=30):
                    pass
                return self.send_json(200, {"message": "OpenAI is reachable."})
            except HTTPError as error:
                if error.code == 401:
                    return self.send_json(200, {"message": "OpenAI is reachable."})
                return self.send_json(502, {"error": "OpenAI returned HTTP " + str(error.code)})
            except (URLError, OSError, ValueError) as error:
                return self.send_json(502, {"error": connection_error(error)})
        if url.path == "/api/surnames":
            q = parse_qs(url.query).get("q", [""])[0][:100]
            with connect() as conn:
                return self.send_json(200, {"items": search(conn, q)})
        if url.path.startswith("/api/surnames/"):
            sid = url.path.rsplit("/", 1)[-1]
            with connect() as conn:
                item = profile(conn, int(sid)) if sid.isdigit() and len(sid) < 10 else None
            return self.send_json(200 if item else 404, item or {"error": "Not found"})
        files = {"/": "index.html", "/explore": "explore.html", "/explore.js": "explore.js", "/explore.css": "explore.css", "/discover": "discover.html", "/discover.js": "discover.js", "/app.js": "app.js", "/language.js": "language.js", "/style.css": "style.css", "/atlas-art.svg": "atlas-art.svg"}
        if url.path == "/photos.json" or url.path.startswith("/photos/"):
            candidate = (WEB / url.path.lstrip("/")).resolve()
            allowed = candidate == (WEB / "photos.json").resolve() or candidate.parent == (WEB / "photos").resolve()
            if allowed and candidate.is_file():
                data = candidate.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", mimetypes.guess_type(candidate.name)[0] or "application/octet-stream")
                self.end_headers()
                self.wfile.write(data)
                return
            return self.send_json(404, {"error": "Photo not found"})
        if url.path not in files:
            return self.send_json(404, {"error": "Not found"})
        path = WEB / files[url.path]
        data = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", (mimetypes.guess_type(path.name)[0] or "text/plain") + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path in ("/api/discover", "/api/records"):
            host = self.headers.get("Host", "")
            if host not in ("127.0.0.1:8000", "localhost:8000") or self.headers.get("Origin", "") != "http://" + host:
                return self.send_json(403, {"error": "Use the local application page."})
            try:
                size = int(self.headers.get("Content-Length", 0))
                if not 0 < size <= 16384:
                    raise ValueError("Invalid request size.")
                data = json.loads(self.rfile.read(size))
                if not isinstance(data, dict):
                    raise ValueError("Invalid record.")
                if self.path == "/api/discover":
                    return self.send_json(200, draft_record(data.get("name"), data.get("spelling", ""),
                        data.get("sourceUrl", ""), data.get("sourceText", "")))
                return self.send_json(201, {"id": save_record(data)})
            except (ValueError, TypeError) as error:
                return self.send_json(400, {"error": str(error)})
            except RuntimeError as error:
                return self.send_json(502, {"error": str(error)})
        if self.path == "/api/connect-local":
            host = self.headers.get("Host", "")
            if host not in ("127.0.0.1:8000", "localhost:8000") or self.headers.get("Origin", "") != "http://" + host:
                return self.send_json(403, {"error": "Use the local application page."})
            try:
                llm.connect_local()
                return self.send_json(200, {"provider": "ollama"})
            except RuntimeError as error:
                return self.send_json(400, {"error": str(error)})
        if self.path == "/api/connect":
            # Only the local application page may configure this process.
            host = self.headers.get("Host", "")
            origin = self.headers.get("Origin", "")
            if host not in ("127.0.0.1:8000", "localhost:8000") or origin != "http://" + host:
                return self.send_json(403, {"error": "Use the local application page."})
            try:
                size = int(self.headers.get("Content-Length", 0))
                if not 0 < size <= 2048:
                    raise ValueError()
                key = json.loads(self.rfile.read(size))["key"].strip()
                if not isinstance(key, str) or not key.isascii() or not key.startswith("sk-") or any(c.isspace() for c in key):
                    raise ValueError()
            except (ValueError, KeyError, TypeError, AttributeError):
                return self.send_json(400, {"error": "Enter a valid API key."})
            request = Request("https://api.openai.com/v1/models", headers={"Authorization": "Bearer " + key})
            try:
                with urlopen(request, timeout=35):
                    pass
            except HTTPError as error:
                return self.send_json(400, {"error": "OpenAI rejected the connection (HTTP " + str(error.code) + ")."})
            except (URLError, OSError, ValueError) as error:
                return self.send_json(502, {"error": connection_error(error)})
            os.environ["OPENAI_API_KEY"] = key
            llm.connect_openai()
            return self.send_json(200, {"configured": True})
        if self.path not in ("/api/ask", "/api/ask-local", "/api/research-ask"):
            return self.send_json(404, {"error": "Not found"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 4096:
                raise ValueError()
            data = json.loads(self.rfile.read(size))
            sid = data["id"]
            question = data["question"]
            if type(sid) is not int or not isinstance(question, str) or not 1 <= len(question.strip()) <= 500:
                raise ValueError()
        except (ValueError, KeyError, TypeError):
            return self.send_json(400, {"error": "Provide an integer id and a question of 1–500 characters."})
        with connect() as conn:
            item = profile(conn, sid)
        if not item:
            return self.send_json(404, {"error": "Surname not found"})
        try:
            if self.path == "/api/research-ask":
                articles = find_articles(item["name"])
                enriched = dict(item)
                enriched["claims"] = item["claims"] + [
                    {"category": "unverified web candidate", "text": a["text"],
                     "source": a["title"], "url": a["url"]} for a in articles]
                enriched["research_note"] = "Web search results may refer to unrelated people. Do not infer lineage or origin from a name match."
                return self.send_json(200, llm.local_answer(enriched, question.strip()))
            result = llm.local_answer(item, question.strip()) if self.path == "/api/ask-local" else answer(item, question.strip())
            return self.send_json(200, result)
        except RuntimeError as exc:
            return self.send_json(502, {"error": str(exc)})

if __name__ == "__main__":
    initialize()
    print("Tunisian Archive: http://127.0.0.1:8000", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
