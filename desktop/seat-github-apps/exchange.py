#!/usr/bin/env python3
"""t236: one-click GitHub App create + save PEM. No AI.

   python3 desktop/seat-github-apps/exchange.py
   then open http://127.0.0.1:8745/ as whyyyyyai.
"""
from __future__ import annotations

import json
import os
import ssl
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEATS = json.loads((HERE / "seats.json").read_text())
PORT = 8745
STORE = Path.home() / ".config/comms-deck/seat-apps"
REDIRECT = f"http://127.0.0.1:{PORT}/callback"


def manifest(app: str) -> str:
    body = {
        "name": app,
        "url": "https://github.com/whyyyyyai/comms-deck",
        "hook_attributes": {"url": "http://127.0.0.1/unused", "active": False},
        "redirect_url": REDIRECT,
        "callback_urls": [REDIRECT],
        "setup_url": REDIRECT,
        "public": False,
        "default_permissions": {
            "contents": "write",
            "pull_requests": "write",
            "issues": "write",
            "metadata": "read",
        },
    }
    return json.dumps(body)


def page() -> bytes:
    rows = []
    for s in SEATS["seats"]:
        app = s["app"]
        done = (STORE / app / "app_id").exists()
        mark = " already saved" if done else ""
        rows.append(
            f"""<form method="post" action="https://github.com/settings/apps/new">
<input type="hidden" name="manifest" value='{manifest(app)}'>
<button type="submit">{s["seat"]} / {s["desk"]} → {app}[bot]</button>{mark}
</form>"""
        )
    html = f"""<!doctype html>
<meta charset="utf-8">
<title>t236 seat GitHub Apps</title>
<body>
<h1>Create one GitHub App per seat</h1>
<p>Logged in as <b>whyyyyyai</b>. Click Create, submit GitHub's form.
The helper on this port saves the private key. Then Install the app on
the whyyyyyai account.</p>
<p>Human: {SEATS["human"]}. Machine: {SEATS["machine"]}.</p>
{''.join(rows)}
</body>
"""
    return html.encode()


def convert(code: str) -> dict:
    url = f"https://api.github.com/app-manifests/{urllib.parse.quote(code)}/conversions"
    req = urllib.request.Request(url, data=b"", method="POST")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
        return json.loads(r.read().decode())


def save(info: dict) -> Path:
    slug = info.get("slug") or info.get("name")
    dest = STORE / slug
    dest.mkdir(parents=True, exist_ok=True)
    os.chmod(dest, 0o700)
    (dest / "app_id").write_text(str(info["id"]))
    pem = info.get("pem") or ""
    key = dest / "private-key.pem"
    key.write_text(pem)
    os.chmod(key, 0o600)
    (dest / "slug").write_text(slug)
    return dest


class H(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print("seat-apps:", fmt % args)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path in ("/", "/index.html"):
            body = page()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if u.path == "/callback":
            q = urllib.parse.parse_qs(u.query)
            code = (q.get("code") or [""])[0]
            if not code:
                self.send_error(400, "missing code")
                return
            try:
                info = convert(code)
                dest = save(info)
            except Exception as e:
                msg = f"conversion failed: {e}".encode()
                self.send_response(502)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Content-Length", str(len(msg)))
                self.end_headers()
                self.wfile.write(msg)
                return
            slug = info.get("slug") or dest.name
            html = f"""<!doctype html>
<meta charset="utf-8">
<title>saved {slug}</title>
<body>
<p>Saved {slug} (id {info.get("id")}) to {dest}.</p>
<p>Next: <a href="https://github.com/apps/{slug}/installations/new">Install {slug}</a>
on whyyyyyai, then <a href="/">back</a> for the next seat.</p>
</body>
""".encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return
        self.send_error(404)


def main():
    STORE.mkdir(parents=True, exist_ok=True)
    os.chmod(STORE, 0o700)
    httpd = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    print(f"open http://127.0.0.1:{PORT}/ as whyyyyyai")
    httpd.serve_forever()


if __name__ == "__main__":
    main()
