import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import re
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time


ROOT_DIR = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT_DIR / "site"

JSDELIVR_GINGAF_RE = re.compile(
    r"https://cdn\.jsdelivr\.net/npm/@ginga-org-br/gingaf(?:@[^/\"']+)?/dist/gingaf(?:\.min)?\.js"
)
PROD_GINGAF_ORIGIN_RE = re.compile(r"https://ginga\.org\.br/gingaf/")


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True


def is_port_open(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.25)
        return sock.connect_ex((host, port)) == 0


def find_listening_pids(port: int) -> set[int]:
    pids: set[int] = set()
    my_pid = os.getpid()

    if shutil.which("lsof"):
        proc = subprocess.run(
            ["lsof", f"-tiTCP:{port}", "-sTCP:LISTEN"],
            capture_output=True,
            text=True,
            check=False,
        )
        for token in proc.stdout.split():
            if token.isdigit():
                pid = int(token)
                if pid != my_pid:
                    pids.add(pid)
        if pids:
            return pids

    if shutil.which("fuser"):
        proc = subprocess.run(
            ["fuser", "-n", "tcp", str(port)],
            capture_output=True,
            text=True,
            check=False,
        )
        for token in re.findall(r"\b\d+\b", proc.stdout):
            pid = int(token)
            if pid != my_pid:
                pids.add(pid)
        if pids:
            return pids

    if shutil.which("ss"):
        proc = subprocess.run(
            ["ss", "-ltnp", f"sport = :{port}"],
            capture_output=True,
            text=True,
            check=False,
        )
        for match in re.findall(r"pid=(\d+)", proc.stdout):
            pid = int(match)
            if pid != my_pid:
                pids.add(pid)

    return pids


def stop_previous_listener(
    port: int, host: str = "127.0.0.1", timeout: float = 5.0, verbose: bool = False
) -> None:
    if not is_port_open(host, port):
        return
    pids = find_listening_pids(port)
    if not pids:
        return
    if verbose:
        print(
            f"Stopping previous server on {host}:{port} (pid(s): {', '.join(map(str, sorted(pids)))})...",
            flush=True,
        )
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if not is_port_open(host, port):
            return
        time.sleep(0.1)
    for pid in find_listening_pids(port) | pids:
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    kill_deadline = time.monotonic() + 2.0
    while time.monotonic() < kill_deadline:
        if not is_port_open(host, port):
            return
        time.sleep(0.1)


def wait_for_port(
    host: str,
    port: int,
    timeout: float = 30.0,
    proc: subprocess.Popen | None = None,
    output_lines: list[str] | None = None,
) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if is_port_open(host, port):
            return
        if proc is not None and proc.poll() is not None:
            details = "".join(output_lines or []).strip()
            msg = f"Local gingaf CDN exited with code {proc.returncode}"
            if details:
                msg = f"{msg}:\n{details}"
            raise RuntimeError(msg)
        time.sleep(0.2)
    raise TimeoutError(f"Timed out waiting for local gingaf CDN on {host}:{port}")


def make_handler(site_dir: Path, cdn_script_url: str, verbose: bool = False):
    class LocalGingafSiteHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(site_dir), **kwargs)

        def log_message(self, format, *args):
            if verbose:
                super().log_message(format, *args)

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
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args(argv)

    site_dir = Path(args.site_dir).resolve()
    if not site_dir.is_dir():
        raise FileNotFoundError(f"Built site directory not found: {site_dir}")

    stop_previous_listener(args.port, host=args.host, verbose=args.verbose)

    cdn_proc = None
    cdn_output_lines: list[str] = []
    if not args.no_spawn_cdn:
        stop_previous_listener(args.cdn_port, host="127.0.0.1", verbose=args.verbose)
        gingaf_dir = Path(args.gingaf_dir).resolve()
        if args.verbose:
            cdn_proc = subprocess.Popen(
                ["make", "-C", str(gingaf_dir), "serve-cdn", f"CDN_PORT={args.cdn_port}"],
                stdout=sys.stdout,
                stderr=sys.stderr,
                start_new_session=True,
            )
        else:
            cdn_proc = subprocess.Popen(
                ["make", "-C", str(gingaf_dir), "serve-cdn", f"CDN_PORT={args.cdn_port}"],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                start_new_session=True,
            )

            def drain_cdn_output() -> None:
                assert cdn_proc is not None and cdn_proc.stdout is not None
                for line in cdn_proc.stdout:
                    cdn_output_lines.append(line)
                    if line.startswith("GINGAF_CDN="):
                        print(line.rstrip(), flush=True)

            threading.Thread(target=drain_cdn_output, daemon=True).start()

        wait_for_port(
            "127.0.0.1",
            args.cdn_port,
            timeout=180.0,
            proc=cdn_proc,
            output_lines=cdn_output_lines,
        )

    cdn_script_url = f"http://{args.host}:{args.cdn_port}/gingaf.min.js"
    handler = make_handler(site_dir, cdn_script_url, verbose=args.verbose)
    server = ReusableThreadingHTTPServer((args.host, args.port), handler)

    def shutdown(_signum=None, _frame=None):
        threading.Thread(target=server.shutdown, daemon=True).start()

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    print(f"GINGA_ORG=http://{args.host}:{args.port}/", flush=True)

    try:
        server.serve_forever()
    finally:
        server.server_close()
        if cdn_proc is not None and cdn_proc.poll() is None:
            try:
                os.killpg(cdn_proc.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                cdn_proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(cdn_proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
