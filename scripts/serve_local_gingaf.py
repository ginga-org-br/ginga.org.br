import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import signal
import socket
import subprocess
import sys
import time


ROOT_DIR = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT_DIR / "site"

JSDELIVR_GINGAF_RE = re.compile(
    r"https://cdn\.jsdelivr\.net/npm/@ginga-org-br/gingaf(?:@[^/\"']+)?/dist/gingaf(?:\.min)?\.js"
)
PROD_GINGAF_ORIGIN_RE = re.compile(r"https://ginga\.org\.br/gingaf/")


def is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.25)
        return sock.connect_ex((host, port)) == 0


def wait_for_port(host: str, port: int, timeout: float = 30.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if is_port_open(host, port):
            return
        time.sleep(0.2)
    raise TimeoutError(f"Timed out waiting for local gingaf CDN on {host}:{port}")


def make_handler(site_dir: Path, cdn_script_url: str):
    class LocalGingafSiteHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(site_dir), **kwargs)

        def _rewrite_html_bytes(self, raw: bytes) -> bytes:
            text = raw.decode("utf-8", errors="replace")
            text = JSDELIVR_GINGAF_RE.sub(cdn_script_url, text)
            text = PROD_GINGAF_ORIGIN_RE.sub("/gingaf/", text)
            return text.encode("utf-8")

        def send_head(self):
            path = Path(self.translate_path(self.path))
            if path.is_dir():
                if not self.path.split("?", 1)[0].endswith("/"):
                    parts = self.path.split("?", 1)
                    target = parts[0] + "/" + ("?" + parts[1] if len(parts) > 1 else "")
                    self.send_response(301)
                    self.send_header("Location", target)
                    self.end_headers()
                    return None
                for index in ("index.html", "index.htm"):
                    candidate = path / index
                    if candidate.is_file():
                        path = candidate
                        break

            if path.is_file() and path.suffix.lower() in (".html", ".htm"):
                payload = self._rewrite_html_bytes(path.read_bytes())
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(payload)))
                self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
                self.end_headers()
                self._rewritten_payload = payload
                return None

            self._rewritten_payload = None
            return super().send_head()

        def do_GET(self):
            self._rewritten_payload = None
            f = self.send_head()
            if self._rewritten_payload is not None:
                self.wfile.write(self._rewritten_payload)
                return
            if f:
                try:
                    self.copyfile(f, self.wfile)
                finally:
                    f.close()

        def do_HEAD(self):
            self._rewritten_payload = None
            f = self.send_head()
            if f:
                f.close()

    return LocalGingafSiteHandler


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--site-dir", default=str(SITE_DIR))
    parser.add_argument("--gingaf-dir", default=str(ROOT_DIR.parent / "gingaf"))
    parser.add_argument("--cdn-port", type=int, default=5174)
    parser.add_argument("--no-spawn-cdn", action="store_true")
    args = parser.parse_args(argv)

    site_dir = Path(args.site_dir).resolve()
    if not site_dir.is_dir():
        raise FileNotFoundError(f"Built site directory not found: {site_dir}")

    cdn_proc = None
    if not args.no_spawn_cdn and not is_port_open("127.0.0.1", args.cdn_port):
        gingaf_dir = Path(args.gingaf_dir).resolve()
        cdn_proc = subprocess.Popen(
            ["make", "-C", str(gingaf_dir), "serve-cdn", f"CDN_PORT={args.cdn_port}"],
            stdout=sys.stdout,
            stderr=sys.stderr,
        )
        wait_for_port("127.0.0.1", args.cdn_port, timeout=180.0)

    cdn_script_url = f"http://{args.host}:{args.cdn_port}/gingaf.min.js"
    handler = make_handler(site_dir, cdn_script_url)
    server = ThreadingHTTPServer((args.host, args.port), handler)

    def shutdown(_signum=None, _frame=None):
        server.shutdown()

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    print(f"GINGA_ORG_READY=http://{args.host}:{args.port}/")
    print(f"  site:       http://{args.host}:{args.port}/en/")
    print(f"  player:     http://{args.host}:{args.port}/gingaf/")
    print(f"  playground: http://{args.host}:{args.port}/gingaf/playground/")
    print(f"  handbook:   http://{args.host}:{args.port}/en/gingancl/handbook/media/")
    print(f"  local CDN:  {cdn_script_url}", flush=True)

    try:
        server.serve_forever()
    finally:
        server.server_close()
        if cdn_proc is not None and cdn_proc.poll() is None:
            cdn_proc.terminate()
            try:
                cdn_proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                cdn_proc.kill()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
