#!/usr/bin/env python3
"""Zoth Studio Local Workstation & Flavor Control Server (127.0.0.1:3840).
Pure Python 3 stdlib — zero external runtime dependencies.
"""

from __future__ import annotations

import argparse
import http.server
import json
import os
import shutil
import socketserver
import subprocess
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ZOTH_FLAVOR_BIN = shutil.which("zoth-flavor") or str(HERE.parent.parent / "bin/zoth-flavor")


def call_flavor(*args: str) -> dict[str, Any]:
    cmd = [ZOTH_FLAVOR_BIN, *args]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    try:
        data = json.loads(res.stdout) if res.stdout.strip() else {}
    except json.JSONDecodeError:
        data = {"raw": res.stdout.strip()}
    data.setdefault("ok", res.returncode == 0)
    if res.stderr.strip():
        data["stderr"] = res.stderr.strip()
    return data


class ZothStudioHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        return

    def _send_json(self, code: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def _send_file(self, path: Path, content_type: str) -> None:
        if not path.exists():
            self._send_json(404, {"error": "not found"})
            return
        raw = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            self._send_file(HERE / "index.html", "text/html; charset=utf-8")
        elif path == "/health":
            self._send_json(200, {"status": "ok", "service": "zoth-flavor-studio", "version": "1.0.0"})
        elif path == "/api/status":
            self._send_json(200, call_flavor("status", "--json"))
        elif path == "/api/doctor":
            self._send_json(200, call_flavor("doctor", "--json"))
        elif path == "/api/arsenal":
            self._send_json(200, call_flavor("arsenal", "--json"))
        else:
            self._send_json(404, {"error": "unknown endpoint"})

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        length = int(self.headers.get("Content-Length", "0") or "0")
        body = self.rfile.read(min(length, 65536)).decode("utf-8", errors="ignore")
        try:
            data = json.loads(body) if body.strip() else {}
        except json.JSONDecodeError:
            self._send_json(400, {"ok": False, "error": "invalid json"})
            return

        if path == "/api/flavor/apply":
            cmd = ["enable", "--json"]
            reality = str(data.get("reality", "gold"))
            if reality in ("gold", "alchemical", "matrix", "ghost"):
                cmd += ["--reality", reality]
            cursor = int(data.get("cursor_size", 32))
            if cursor in (24, 32, 48):
                cmd += ["--cursor-size", str(cursor)]
            scale = float(data.get("scale", 1.0))
            if 0.8 <= scale <= 2.0:
                cmd += ["--scale", str(scale)]
            if data.get("high_contrast"):
                cmd.append("--high-contrast")
            if data.get("reduced_motion"):
                cmd.append("--reduced-motion")
            if data.get("screen_reader"):
                cmd.append("--screen-reader")
            self._send_json(200, call_flavor(*cmd))
        elif path == "/api/flavor/disable":
            self._send_json(200, call_flavor("disable", "--json"))
        else:
            self._send_json(404, {"ok": False, "error": "unknown endpoint"})


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def main() -> int:
    ap = argparse.ArgumentParser(description="Zoth Flavor Local Studio Workstation")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=int(os.environ.get("ZOTH_STUDIO_PORT", "3840")))
    args = ap.parse_args()
    with ReusableTCPServer((args.host, args.port), ZothStudioHandler) as httpd:
        print(f"[+] Zoth Studio Workstation listening on http://{args.host}:{args.port}", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
