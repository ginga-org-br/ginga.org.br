import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
import json
from pathlib import Path
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request


IGNORED_URL_PREFIXES = (
    "http://www.ncl.org.br/NCL",
    "https://www.ncl.org.br/NCL",
    "http://ncl.org.br/NCL",
    "https://ncl.org.br/NCL",
    "http://www.w3.org/2000/svg",
    "http://www.w3.org/1999/xhtml",
    "http://server_identifier/",
    "https://server_identifier/",
    "https://github.com/ginga-org-br/ginga.org.br/edit/",
)

IGNORED_EXACT_URLS = {
    "http://www.ncl.org.br/",
    "http://www.ginga.org.br/",
    "https://schema.org",
    "https://ginga.org.br/",
}

TLS_FALLBACK_HOSTS = {
    "telemidia.puc-rio.br",
    "www.telemidia.puc-rio.br",
    "gingancl.org.br",
    "www.gingancl.org.br",
    "ncl.org.br",
    "www.ncl.org.br",
}

BOT_PROTECTED_HOSTS = {
    "dl.acm.org",
    "ieeexplore.ieee.org",
    "oracle.com",
    "www.oracle.com",
    "set.org.br",
    "www.set.org.br",
}

TIMEOUT_WARN_HOSTS = {
    "www2.ufjf.br",
}

HEAD_FALLBACK_STATUSES = (400, 403, 404, 405, 500, 501)

USER_AGENT = "Mozilla/5.0 (compatible; ginga-org-br-link-checker/1.0; +https://ginga.org.br)"


class ExternalLinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag == "a" and attr_map.get("href"):
            self.urls.append(attr_map["href"])
        elif tag == "iframe" and attr_map.get("src"):
            self.urls.append(attr_map["src"])
        if attr_map.get("data-playground-src"):
            self.urls.append(attr_map["data-playground-src"])


def should_ignore_url(url):
    if not url:
        return True
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in ("http", "https"):
        return True
    if not parsed.netloc:
        return True
    if url in IGNORED_EXACT_URLS:
        return True
    for prefix in IGNORED_URL_PREFIXES:
        if url.startswith(prefix):
            return True
    return False


def parse_playground_config(raw):
    try:
        parsed = json.loads(raw)
        return parsed if isinstance(parsed, dict) else None
    except Exception:
        pass

    out = []
    i = 0
    n = len(raw)
    while i < n:
        ch = raw[i]
        if ch in ("'", '"'):
            quote = ch
            out.append('"')
            i += 1
            while i < n:
                c = raw[i]
                if c == "\\" and i + 1 < n:
                    nxt = raw[i + 1]
                    if quote == "'" and nxt == "'":
                        out.append("'")
                    else:
                        out.append("\\" + nxt)
                    i += 2
                    continue
                if c == quote:
                    i += 1
                    break
                out.append('\\"' if c == '"' else c)
                i += 1
            out.append('"')
        elif ch.isalpha() or ch in ("_", "$"):
            start = i
            while i < n and (raw[i].isalnum() or raw[i] in ("_", "$")):
                i += 1
            token = raw[start:i]
            j = i
            while j < n and raw[j].isspace():
                j += 1
            if j < n and raw[j] == ":":
                out.append(f'"{token}"')
            else:
                out.append(token)
        else:
            out.append(ch)
            i += 1
    try:
        parsed = json.loads("".join(out))
        return parsed if isinstance(parsed, dict) else None
    except Exception:
        return None


def unwrap_playground_app_url(url):
    parsed = urllib.parse.urlsplit(url)
    if parsed.netloc in ("", "ginga.org.br") and parsed.path.rstrip("/") == "/gingaf/playground":
        params = urllib.parse.parse_qs(parsed.query)
        app_values = params.get("app")
        if app_values:
            return app_values[0]
        config_values = params.get("config")
        if config_values:
            cfg = parse_playground_config(config_values[0])
            if isinstance(cfg, dict) and isinstance(cfg.get("app"), str) and cfg["app"]:
                return cfg["app"]
    return None


def normalize_url(url):
    parsed = urllib.parse.urlsplit(url.strip())
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, parsed.query, ""))


def collect_external_urls(site_dir):
    site_path = Path(site_dir)
    url_referrers = defaultdict(set)

    for html_file in sorted(site_path.rglob("*.html")):
        rel_page = html_file.relative_to(site_path).as_posix()
        parser = ExternalLinkExtractor()
        parser.feed(html_file.read_text(encoding="utf-8", errors="ignore"))
        for raw_url in parser.urls:
            unwrapped = unwrap_playground_app_url(raw_url)
            candidates = [unwrapped] if unwrapped else [raw_url]
            for candidate in candidates:
                normalized = normalize_url(candidate)
                if not should_ignore_url(normalized):
                    url_referrers[normalized].add(rel_page)

    return {url: sorted(pages) for url, pages in sorted(url_referrers.items())}


def request_once(url, method, timeout, context=None):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout, context=context) as resp:
        return resp.status, resp.geturl()


def check_url(url, timeout=15.0, retries=2, host_semaphores=None, lock=None):
    host = urllib.parse.urlsplit(url).netloc.lower()
    sem = None
    if host_semaphores is not None and lock is not None:
        with lock:
            if host not in host_semaphores:
                limit = 2 if host == "github.com" else 4
                host_semaphores[host] = threading.Semaphore(limit)
            sem = host_semaphores[host]

    def _run():
        last_error = None
        last_status = None
        final_url = url
        for attempt in range(retries + 1):
            try:
                status, final_url = request_once(url, "HEAD", timeout)
                if status in HEAD_FALLBACK_STATUSES:
                    status, final_url = request_once(url, "GET", timeout)
                return {
                    "url": url,
                    "ok": 200 <= status < 400,
                    "status": status,
                    "final_url": final_url,
                    "http_upgrade": url.startswith("http://") and final_url.startswith("https://"),
                    "warning": None,
                    "error": None,
                }
            except urllib.error.HTTPError as exc:
                last_status = exc.code
                final_url = exc.geturl() or url
                final_host = (urllib.parse.urlsplit(final_url).hostname or "").lower()
                if exc.code in (403, 418) and (host in BOT_PROTECTED_HOSTS or final_host in BOT_PROTECTED_HOSTS):
                    return {
                        "url": url,
                        "ok": True,
                        "status": exc.code,
                        "final_url": final_url,
                        "http_upgrade": False,
                        "warning": f"HTTP {exc.code} bot-protected host",
                        "error": None,
                    }
                if exc.code == 429:
                    retry_after = exc.headers.get("Retry-After") if exc.headers else None
                    if attempt < retries:
                        delay = float(retry_after) if retry_after and retry_after.isdigit() else 1.5 * (attempt + 1)
                        time.sleep(min(delay, 5.0))
                        continue
                    return {
                        "url": url,
                        "ok": True,
                        "status": 429,
                        "final_url": final_url,
                        "http_upgrade": False,
                        "warning": "HTTP 429 rate-limited",
                        "error": None,
                    }
                if exc.code in HEAD_FALLBACK_STATUSES:
                    try:
                        status, final_url = request_once(url, "GET", timeout)
                        return {
                            "url": url,
                            "ok": 200 <= status < 400,
                            "status": status,
                            "final_url": final_url,
                            "http_upgrade": url.startswith("http://") and final_url.startswith("https://"),
                            "warning": None,
                            "error": None,
                        }
                    except urllib.error.HTTPError as get_exc:
                        get_final_host = (urllib.parse.urlsplit(get_exc.geturl() or final_url).hostname or "").lower()
                        if get_exc.code in (403, 418) and (host in BOT_PROTECTED_HOSTS or get_final_host in BOT_PROTECTED_HOSTS):
                            return {
                                "url": url,
                                "ok": True,
                                "status": get_exc.code,
                                "final_url": get_exc.geturl() or final_url,
                                "http_upgrade": False,
                                "warning": f"HTTP {get_exc.code} bot-protected host",
                                "error": None,
                            }
                        last_status = get_exc.code
                        last_error = f"HTTP {get_exc.code}"
                    except Exception as get_err:
                        last_error = str(get_err)
                else:
                    last_error = f"HTTP {exc.code}"
            except urllib.error.URLError as err:
                reason = err.reason
                if isinstance(reason, ssl.SSLCertVerificationError) and host in TLS_FALLBACK_HOSTS:
                    try:
                        unverified = ssl._create_unverified_context()
                        status, final_url = request_once(url, "GET", timeout, context=unverified)
                        if 200 <= status < 400:
                            return {
                                "url": url,
                                "ok": True,
                                "status": status,
                                "final_url": final_url,
                                "http_upgrade": False,
                                "warning": None,
                                "error": None,
                            }
                    except Exception as tls_err:
                        last_error = str(tls_err)
                else:
                    last_error = str(err)
            except Exception as err:
                last_error = str(err)
            if host in TIMEOUT_WARN_HOSTS and last_error and "timed out" in last_error.lower():
                return {
                    "url": url,
                    "ok": True,
                    "status": last_status or "TIMEOUT",
                    "final_url": final_url,
                    "http_upgrade": False,
                    "warning": last_error,
                    "error": None,
                }
            if attempt < retries:
                time.sleep(0.2 * (attempt + 1))

        return {
            "url": url,
            "ok": False,
            "status": last_status,
            "final_url": final_url,
            "http_upgrade": False,
            "warning": None,
            "error": last_error,
        }

    if sem is not None:
        with sem:
            return _run()
    return _run()


def check_site_links(site_dir, timeout=15.0, workers=8, retries=2):
    url_referrers = collect_external_urls(site_dir)
    results = []
    host_semaphores = {}
    lock = threading.Lock()

    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        future_map = {
            executor.submit(check_url, url, timeout, retries, host_semaphores, lock): (url, referrers)
            for url, referrers in url_referrers.items()
        }
        for future in as_completed(future_map):
            url, referrers = future_map[future]
            entry = future.result()
            entry["referrers"] = referrers
            results.append(entry)

    results.sort(key=lambda item: item["url"])
    return results


def build_arg_parser():
    parser = argparse.ArgumentParser(description="Check external links and playground app URLs in built site.")
    parser.add_argument("--site-dir", default="site", help="Path to the built site directory")
    parser.add_argument("--timeout", type=float, default=15.0, help="Per-request timeout in seconds")
    parser.add_argument("--workers", type=int, default=8, help="Maximum concurrent workers")
    parser.add_argument("--retries", type=int, default=2, help="Number of retries for transient failures")
    parser.add_argument("--json-report", default="", help="Optional path to write JSON report")
    parser.add_argument(
        "--fail-on-http-upgrade",
        action="store_true",
        help="Exit non-zero if plain http:// URLs redirect cleanly to https://",
    )
    return parser


def main(argv=None):
    args = build_arg_parser().parse_args(argv)
    site_dir = Path(args.site_dir)
    if not site_dir.is_dir():
        print(f"Site directory not found: {site_dir}", file=sys.stderr)
        return 2

    results = check_site_links(
        site_dir=site_dir,
        timeout=args.timeout,
        workers=args.workers,
        retries=args.retries,
    )
    broken = [item for item in results if not item["ok"]]
    warnings = [item for item in results if item["ok"] and item.get("warning")]
    upgrades = [item for item in results if item["ok"] and item["http_upgrade"]]

    if args.json_report:
        report_payload = {
            "total": len(results),
            "broken_count": len(broken),
            "warning_count": len(warnings),
            "http_upgrade_count": len(upgrades),
            "results": results,
        }
        Path(args.json_report).write_text(json.dumps(report_payload, indent=2), encoding="utf-8")

    print(
        f"Checked {len(results)} unique external URLs: "
        f"{len(broken)} broken, {len(warnings)} warnings, {len(upgrades)} http->https upgrades."
    )
    for item in broken:
        refs = ", ".join(item["referrers"][:5])
        print(f"BROKEN [{item['status'] or 'ERR'}] {item['url']} ({item['error']}) <- {refs}", file=sys.stderr)
    for item in warnings:
        refs = ", ".join(item["referrers"][:5])
        print(f"WARN [{item['status'] or 'TLS'}] {item['url']} ({item['warning']}) <- {refs}")
    for item in upgrades:
        refs = ", ".join(item["referrers"][:5])
        print(f"UPGRADE {item['url']} -> {item['final_url']} <- {refs}")

    if broken:
        return 1
    if args.fail_on_http_upgrade and upgrades:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
