#!/usr/bin/env python3
"""Print the two homepages to the downloadable CVs in assets/cv/.

The CV is the homepage seen through its print stylesheet, so it is never edited
by hand: change the page, then run this and commit the PDFs with the page.

    python tools/build_cv.py            # rebuild both PDFs
    python tools/build_cv.py --check    # exit 1 if a PDF is older than its page

Needs Chrome or Edge (or set BROWSER_PATH). Stdlib only, like the rest of tools/.
"""
from __future__ import annotations

import functools
import hashlib
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://sathapana.github.io/"
OUT = ROOT / "assets" / "cv"
STAMP = OUT / "sources.json"
PAGES = {
    "Sathapana-Chawananon-CV-EN.pdf": "index.html",
    "Sathapana-Chawananon-CV-FR.pdf": "fr/index.html",
}
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "msedge",
]


def fingerprint(page: str) -> str:
    """Hash of what the PDF is made from; line endings don't count."""
    digest = hashlib.sha256()
    for name in (page, "assets/css/style.css"):
        digest.update((ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
    return digest.hexdigest()


def browser() -> str:
    for candidate in filter(None, [os.environ.get("BROWSER_PATH"), *BROWSERS]):
        found = shutil.which(candidate) or (candidate if Path(candidate).is_file() else None)
        if found:
            return found
    sys.exit("No Chrome or Edge found; set BROWSER_PATH.")


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serve the site, with links made absolute so the PDF points at the live pages."""

    def do_GET(self):
        page = self.path.split("?")[0].lstrip("/")
        if page not in PAGES.values():
            return super().do_GET()
        source = (ROOT / page).read_text(encoding="utf-8")
        body = re.sub(
            r'(<a\b[^>]*?\bhref=")([^"]*)"',
            lambda m: f'{m.group(1)}{urljoin(SITE + page, m.group(2))}"',
            source,
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def build() -> None:
    exe = browser()
    OUT.mkdir(parents=True, exist_ok=True)
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for name, page in PAGES.items():
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
                pdf = Path(tmp) / "cv.pdf"
                subprocess.run([
                    exe, "--headless=new", "--disable-gpu", "--lang=en-US",
                    f"--user-data-dir={Path(tmp) / 'profile'}", "--no-pdf-header-footer",
                    "--virtual-time-budget=5000", f"--print-to-pdf={pdf}",
                    f"http://127.0.0.1:{server.server_port}/{page}",
                ], check=True, timeout=120, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                shutil.copyfile(pdf, OUT / name)
            print(f"{name}: {(OUT / name).stat().st_size // 1024} kB")
    finally:
        server.shutdown()
    stamps = {name: fingerprint(page) for name, page in PAGES.items()}
    STAMP.write_text(json.dumps(stamps, indent=2) + "\n", encoding="utf-8", newline="\n")


def check() -> int:
    stamps = json.loads(STAMP.read_text(encoding="utf-8")) if STAMP.exists() else {}
    stale = [name for name, page in PAGES.items()
             if not (OUT / name).exists() or stamps.get(name) != fingerprint(page)]
    for name in stale:
        print(f"out of date: {name} (run python tools/build_cv.py)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv[1:] else build())
