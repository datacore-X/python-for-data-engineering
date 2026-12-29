"""A tiny practice API for the course. No sign-up, no internet, no key to buy.
In the notebook:  import practice_api   ->  http://127.0.0.1:8000
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

CITIES = ["Pune", "Delhi", "Surat"]
ORDERS = [{"id": i, "city": CITIES[i % 3], "amount": 100 + i * 37 % 900} for i in range(1, 13)]
KEY = "practice-key"
_busy = {"count": 0}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        if url.path == "/orders":
            rows = [o for o in ORDERS if q.get("city") in (None, o["city"])]
            page, size = int(q.get("page", 1)), int(q.get("size", 5))
            part = rows[(page - 1) * size: page * size]
            return self.send(200, {"page": page, "orders": part, "has_more": page * size < len(rows)})
        if url.path.startswith("/orders/"):
            n = url.path.split("/")[-1]
            hit = [o for o in ORDERS if str(o["id"]) == n]
            return self.send(200, hit[0]) if hit else self.send(404, {"error": "order not found"})
        if url.path == "/private":
            ok = self.headers.get("Authorization") == f"Bearer {KEY}"
            return self.send(200, {"secret_report": "ok"}) if ok else self.send(401, {"error": "missing or wrong key"})
        if url.path == "/slow":
            import time
            time.sleep(3)
            return self.send(200, {"status": "finally"})
        if url.path == "/busy":
            _busy["count"] += 1
            if _busy["count"] % 3:
                return self.send(503, {"error": "server busy"})
            return self.send(200, {"status": "ready"})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(size) or b"{}")
        except json.JSONDecodeError:
            return self.send(400, {"error": "body is not JSON"})
        if self.path != "/orders" or "city" not in data:
            return self.send(400, {"error": "city is required"})
        self.send(201, {"id": len(ORDERS) + 1, **data})


server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
print("Practice API is running at http://127.0.0.1:8000")
