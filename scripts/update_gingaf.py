import argparse
import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request


ROOT_DIR = Path(__file__).resolve().parent.parent
PACKAGE_NAME = "@ginga-org-br/gingaf"
NPM_LATEST_URL = f"https://registry.npmjs.org/{PACKAGE_NAME}/latest"
JSDELIVR_URL_TEMPLATE = (
    f"https://cdn.jsdelivr.net/npm/{PACKAGE_NAME}@{{version}}/dist/gingaf.min.js"
)
JSDELIVR_PIN_RE = re.compile(
    r"(https://cdn\.jsdelivr\.net/npm/@ginga-org-br/gingaf@)([^/\"']+)(/dist/gingaf\.min\.js)"
)
TARGET_FILES = (
    ROOT_DIR / "docs" / "gingaf" / "index.html",
    ROOT_DIR / "docs" / "gingaf" / "playground" / "index.html",
)


def fetch_latest_version(registry_url=NPM_LATEST_URL, timeout=15):
    req = urllib.request.Request(
        registry_url,
        headers={"Accept": "application/json", "User-Agent": "ginga.org.br-update"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    version = str(data.get("version") or "").strip()
    if not version:
        raise ValueError(f"Missing version field in {registry_url}")
    return version


def verify_jsdelivr_asset(version, url_template=JSDELIVR_URL_TEMPLATE, timeout=15):
    url = url_template.format(version=version)
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(
            url,
            method=method,
            headers={"User-Agent": "ginga.org.br-update"},
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if 200 <= resp.status < 300:
                    return url
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (404, 405, 501):
                continue
            raise RuntimeError(f"jsDelivr asset check failed ({exc.code}): {url}") from exc
    raise RuntimeError(f"jsDelivr asset check failed: {url}")


def update_gingaf_files(version, files=TARGET_FILES):
    clean_version = version.strip().lstrip("v")
    if not clean_version:
        raise ValueError("Version must be non-empty")

    results = []
    for path in files:
        file_path = Path(path)
        text = file_path.read_text(encoding="utf-8")
        old_versions = [m.group(2) for m in JSDELIVR_PIN_RE.finditer(text)]
        if not old_versions:
            raise ValueError(f"No jsDelivr gingaf script tag found in {file_path}")
        new_text = JSDELIVR_PIN_RE.sub(rf"\g<1>{clean_version}\g<3>", text)
        changed = new_text != text
        if changed:
            file_path.write_text(new_text, encoding="utf-8")
        results.append((file_path, old_versions, changed))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="")
    parser.add_argument("--registry-url", default=NPM_LATEST_URL)
    parser.add_argument("--skip-verify", action="store_true")
    args = parser.parse_args(argv)

    version = args.version.strip().lstrip("v") or fetch_latest_version(args.registry_url)
    if not args.skip_verify:
        verify_jsdelivr_asset(version)

    results = update_gingaf_files(version)
    changed_count = sum(1 for _, _, changed in results if changed)
    if changed_count:
        print(f"Updated {PACKAGE_NAME} to {version} in {changed_count} file(s).")
    else:
        print(f"{PACKAGE_NAME} is already at {version}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
