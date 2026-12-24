#!/usr/bin/env python3
"""Serve the scene and save the frames it posts.

  python3 scene/render_server.py [port]      (default 8765, localhost only)
Open  http://127.0.0.1:8765/index.html?theme=light&shot=hero&post=1  in a browser:
frames land in scene/out/<shot>-<theme>/f0000.png ...
"""
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
SETS = {f"{shot}-{theme}" for shot in ("hero", "g1", "g2", "g3", "g4") for theme in ("light", "dark")}
MAX_FRAMES = 2000
PNG = b"\x89PNG\r\n\x1a\n"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_POST(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        name, idx = qs.get("set", [""])[0], qs.get("i", [""])[0]
        port = self.server.server_address[1]
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        origin = self.headers.get("Origin", "")
        if self.headers.get("Host") not in hosts or origin not in {f"http://{h}" for h in hosts}:
            self.send_error(403)  # only this page, on this machine, may post frames
            return
        if u.path != "/frame" or name not in SETS or not idx.isdigit() or int(idx) >= MAX_FRAMES:
            self.send_error(400)
            return
        size = int(self.headers.get("Content-Length", 0))
        if not 8 <= size <= 20_000_000:
            self.send_error(413)
            return
        data = self.rfile.read(size)
        if not data.startswith(PNG):
            self.send_error(415)
            return
        folder = OUT / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"f{int(idx):04d}.png").write_bytes(data)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
