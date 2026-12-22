#!/usr/bin/env python3
"""NovaFlasher local companion. Status-only preview; disk writing is not implemented."""
import json
import os
import platform
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 38471
ALLOWED_ORIGINS = {"https://hansithwin8.github.io"}

class Handler(BaseHTTPRequestHandler):
    server_version = "NovaFlasher/0.1"

    def _send(self, code, payload, origin=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if origin in ALLOWED_ORIGINS:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        origin = self.headers.get("Origin", "")
        if origin not in ALLOWED_ORIGINS:
            return self._send(403, {"ok": False, "error": "Origin not allowed"})
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", origin)
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()

    def do_GET(self):
        origin = self.headers.get("Origin", "")
        if self.path != "/status":
            return self._send(404, {"ok": False, "error": "Not found"}, origin)
        if origin not in ALLOWED_ORIGINS:
            return self._send(403, {"ok": False, "error": "Website origin not allowed"}, origin)
        return self._send(200, {
            "ok": True,
            "name": "NovaFlasher",
            "version": "0.1.0",
            "platform": platform.system().lower(),
            "flash_ready": False,
            "message": "Helper connected. USB writing is not enabled in this preview."
        }, origin)

    def log_message(self, fmt, *args):
        print("NovaFlasher:", fmt % args, flush=True)

if __name__ == "__main__":
    print(f"NovaFlasher status helper listening on http://{HOST}:{PORT}", flush=True)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
