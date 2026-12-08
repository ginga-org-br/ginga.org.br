import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request


IGNORED_URL_PREFIXES = (
    "http://www.ncl.org.br/NCL",
    "https://www.ncl.org.br/NCL",
    "http://www.w3.org/2000/svg",
    "http://www.w3.org/1999/xhtml",
    "http://server_identifier/",
    "https://server_identifier/",
)

IGNORED_EXACT_URLS = {
    "http://www.ncl.org.br/",
    "http://www.ginga.org.br/",
    "https://schema.org",
    "https://ginga.org.br/",
}

USER_AGENT = "ginga-org-br-link-checker/1.0 (+https://ginga.org.br)"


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


def unwrap_playground_app_url(url):
    parsed = urllib.parse.urlsplit(url)
    if parsed.netloc == "ginga.org.br" and parsed.path.rstrip("/") == "/gingaf/playground":
        params = urllib.parse.parse_qs(parsed.query)
        app_values = params.get("app")
        if app_values:
            return app_values[0]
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


def request_once(url, method, timeout):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.geturl()


def check_url(url, timeout=15.0, retries=2, host_semaphores=None, lock=None):
    host = urllib.parse.urlsplit(url).netloc.lower()
    sem = None
    if host_semaphores is not None and lock is not None:
        with lock:
            if host not in host_semaphores:
                host_semaphores[host] = threading.Semaphore(4)
            sem = host_semaphores[host]

    def _run():
        last_error = None
        last_status = None
        final_url = url
        for attempt in range(retries + 1):
            try:
                status, final_url = request_once(url, "HEAD", timeout)
                if status in (403, 405, 501):
                    status, final_url = request_once(url, "GET", timeout)
                return {
                    "url": url,
                    "ok": 200 <= status < 400,
                    "status": status,
                    "final_url": final_url,
                    "http_upgrade": url.startswith("http://") and final_url.startswith("https://"),
                    "error": None,
                }
            except urllib.error.HTTPError as exc:
                last_status = exc.code
                final_url = exc.geturl() or url
                if exc.code in (403, 405, 501):
                    try:
                        status, final_url = request_once(url, "GET", timeout)
                        return {
                            "url": url,
                            "ok": 200 <= status < 400,
                            "status": status,
                            "final_url": final_url,
                            "http_upgrade": url.startswith("http://") and final_url.startswith("https://"),
                            "error": None,
                        }
                    except urllib.error.HTTPError as get_exc:
                        last_status = get_exc.code
                        last_error = f"HTTP {get_exc.code}"
                    except Exception as get_err:
                        last_error = str(get_err)
                else:
                    last_error = f"HTTP {exc.code}"
            except Exception as err:
                last_error = str(err)
            if attempt < retries:
                time.sleep(0.2 * (attempt + 1))

        return {
            "url": url,
            "ok": False,
            "status": last_status,
            "final_url": final_url,
            "http_upgrade": False,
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
    upgrades = [item for item in results if item["ok"] and item["http_upgrade"]]

    if args.json_report:
        report_payload = {
            "total": len(results),
            "broken_count": len(broken),
            "http_upgrade_count": len(upgrades),
            "results": results,
        }
        Path(args.json_report).write_text(json.dumps(report_payload, indent=2), encoding="utf-8")

    print(f"Checked {len(results)} unique external URLs: {len(broken)} broken, {len(upgrades)} http->https upgrades.")
    for item in broken:
        refs = ", ".join(item["referrers"][:5])
        print(f"BROKEN [{item['status'] or 'ERR'}] {item['url']} ({item['error']}) <- {refs}", file=sys.stderr)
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
