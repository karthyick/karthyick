#!/usr/bin/env python3
"""Serve the scene and save the frames it posts.

  python3 scene/render_server.py [port]      (default 8765, localhost only)
Open  http://127.0.0.1:8765/index.html?theme=light&shot=hero&post=1  in a browser:
frames land in scene/out/<shot>-<theme>/f0000.png ...
"""
import re
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_POST(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        name, idx = qs.get("set", [""])[0], qs.get("i", [""])[0]
        if u.path != "/frame" or not re.fullmatch(r"[a-z0-9-]{1,40}", name) or not idx.isdigit():
            self.send_error(400)
            return
        size = int(self.headers.get("Content-Length", 0))
        if size > 20_000_000:
            self.send_error(413)
            return
        folder = OUT / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"f{int(idx):04d}.png").write_bytes(self.rfile.read(size))
        self.send_response(204)
        self.end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
