from html.parser import HTMLParser
import http.server
import importlib.util
import json
import posixpath
import re
import socketserver
import struct
import subprocess
import sys
import threading
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

import pytest

from conftest import DOCS_DIR, LOCALES, ROOT_DIR, SITE_DIR


def load_deploy_folder_module():
    script_path = ROOT_DIR / "scripts" / "deploy_folder.py"
    spec = importlib.util.spec_from_file_location("deploy_folder", script_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def collect_nav_files(node):
    entries = []
    if isinstance(node, list):
        for item in node:
            entries.extend(collect_nav_files(item))
    elif isinstance(node, dict):
        for title, value in node.items():
            if isinstance(value, str):
                entries.append((title, value))
            else:
                entries.extend(collect_nav_files(value))
    return entries


def md_path_to_site_html(rel_md_path):
    posix_path = rel_md_path.replace("\\", "/")
    if posix_path.endswith("/index.md"):
        return SITE_DIR / posix_path[:-len("index.md")] / "index.html"
    if posix_path == "index.md":
        return SITE_DIR / "index.html"
    return SITE_DIR / posix_path[:-len(".md")] / "index.html"


class AssetAndLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.srcs = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag == "a" and "href" in attr_map:
            self.hrefs.append(attr_map["href"])
        elif tag == "img" and "src" in attr_map:
            self.srcs.append(attr_map["src"])


def test_zensical_config_nav_matches_docs_on_disk(zensical_config):
    nav_entries = collect_nav_files(zensical_config["project"]["nav"])
    nav_paths = {path for _, path in nav_entries}
    disk_paths = {
        p.relative_to(DOCS_DIR).as_posix() for p in DOCS_DIR.rglob("*.md")
    }

    assert len(nav_entries) == len(nav_paths), (
        "Duplicate documentation entries detected in zensical.toml nav."
    )
    assert sorted(nav_paths - disk_paths) == []

    unlisted_paths = sorted(disk_paths - nav_paths)
    for rel_path in unlisted_paths:
        match = re.fullmatch(
            r"(pt|en|es)/guides/(?!index\.md$)([^/]+\.md)", rel_path
        )
        assert match is not None, (
            f"Unexpected unlisted markdown file outside guides: {rel_path}"
        )
        lang, guide_filename = match.groups()
        guides_index = (DOCS_DIR / lang / "guides" / "index.md").read_text(
            encoding="utf-8"
        )
        assert guide_filename in guides_index

    for lang in LOCALES:
        assert f"{lang}/guides/index.md" in nav_paths
        assert f"{lang}/guides/tv3.0-architecture.md" in unlisted_paths
        dev_tools_text = (DOCS_DIR / lang / "development-tools.md").read_text(
            encoding="utf-8"
        )
        assert "Alan Guedes" not in dev_tools_text
        assert "NCL Composer" not in dev_tools_text
        assert "NCL Eclipse" not in dev_tools_text


def test_all_nav_pages_built_with_nonempty_html(built_site, zensical_config):
    nav_entries = collect_nav_files(zensical_config["project"]["nav"])
    for _, rel_md in nav_entries:
        html_path = md_path_to_site_html(rel_md)
        assert html_path.is_file(), f"Missing built HTML {html_path}"
        assert html_path.stat().st_size > 0


def test_configured_assets_sitemap_and_pdfs(built_site, zensical_config):
    project = zensical_config["project"]
    for rel_path in project.get("extra_javascript", []):
        assert (DOCS_DIR / rel_path).is_file()
        assert (built_site / rel_path).is_file()

    for rel_path in project.get("extra_css", []):
        assert (DOCS_DIR / rel_path).is_file()
        assert (built_site / rel_path).is_file()

    theme = project.get("theme", {})
    for key in ("logo", "favicon"):
        rel_path = theme.get(key)
        if rel_path:
            assert (DOCS_DIR / rel_path).is_file()
            assert (built_site / rel_path).is_file()

    snippets = (
        project.get("markdown_extensions", {})
        .get("pymdownx", {})
        .get("snippets", {})
    )
    for inc_path in snippets.get("auto_append", []):
        assert (ROOT_DIR / inc_path).is_file()

    sitemap_path = built_site / "sitemap.xml"
    assert sitemap_path.is_file()
    tree = ET.parse(sitemap_path)
    locs = [
        elem.text
        for elem in tree.getroot().iter()
        if elem.tag.endswith("loc") and elem.text
    ]
    assert len(locs) > 0
    for lang in LOCALES:
        assert any(f"/{lang}/" in loc for loc in locs)

    src_pdfs = sorted((DOCS_DIR / "assets" / "pdf").glob("*.pdf"))
    assert len(src_pdfs) > 0
    for src_pdf in src_pdfs:
        built_pdf = built_site / "assets" / "pdf" / src_pdf.name
        assert built_pdf.is_file(), f"Missing built PDF {built_pdf}"
        assert built_pdf.read_bytes().startswith(b"%PDF-")
        assert built_pdf.stat().st_size == src_pdf.stat().st_size


def test_no_broken_internal_links_or_images(built_site):
    broken_links = []
    broken_images = []

    for html_file in sorted(built_site.rglob("*.html")):
        rel_dir = html_file.relative_to(built_site).parent.as_posix()
        if rel_dir == ".":
            rel_dir = ""

        parser = AssetAndLinkParser()
        parser.feed(html_file.read_text(encoding="utf-8", errors="ignore"))

        for items, bucket in (
            (parser.hrefs, broken_links),
            (parser.srcs, broken_images),
        ):
            for raw in items:
                if not raw or raw.startswith(
                    ("#", "mailto:", "tel:", "javascript:", "data:")
                ):
                    continue
                parsed = urlsplit(raw)
                if parsed.scheme in ("http", "https"):
                    continue
                path = unquote(parsed.path)
                if not path:
                    continue
                if path.startswith("/"):
                    resolved = posixpath.normpath(path.lstrip("/"))
                else:
                    resolved = posixpath.normpath(posixpath.join(rel_dir, path))
                if resolved == ".":
                    resolved = ""
                target = built_site / resolved
                exists = target.is_file() or (
                    target.is_dir() and (target / "index.html").is_file()
                )
                if not exists:
                    bucket.append(
                        (html_file.relative_to(built_site).as_posix(), raw, resolved)
                    )

    assert broken_links == []
    assert broken_images == []


@pytest.mark.parametrize("lang", LOCALES)
def test_handbook_xml_tag_titles_are_escaped_in_navigation(built_site, lang):
    group_samples = (
        ("gingancl/handbook/media/index.html", ("area", "body", "head", "media", "meta")),
        ("gingancl/handbook/link/index.html", ("link",)),
    )
    for rel_path, critical_tags in group_samples:
        html = (built_site / lang / rel_path).read_text(encoding="utf-8")
        match = re.search(
            r'<nav class="md-nav md-nav--primary[^"]*".*?</nav>\s*</div>',
            html,
            re.S,
        )
        assert match is not None
        nav_html = match.group(0)
        for tag_name in critical_tags:
            assert f"&lt;{tag_name}&gt;" in nav_html
            assert not re.search(
                rf'<span class="md-ellipsis">\s*<{tag_name}>\s*</span>', nav_html
            )


def test_handbook_element_pages_render_tables_and_frontmatter(built_site):
    for lang in LOCALES:
        handbook_dir = DOCS_DIR / lang / "gingancl" / "handbook"
        for md_file in sorted(handbook_dir.glob("*.md")):
            if md_file.stem in ("about", "footer"):
                continue
            md_text = md_file.read_text(encoding="utf-8")
            assert md_text.startswith("---\n")
            assert "title:" in md_text.split("---", 2)[1]

            built_html = (
                built_site
                / lang
                / "gingancl"
                / "handbook"
                / md_file.stem
                / "index.html"
            )
            assert built_html.is_file()
            html = built_html.read_text(encoding="utf-8")
            assert "<table" in html


def test_theme_palette_toggle_switches_color_scheme(browser, site_server):
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    try:
        page.goto(site_server.url("/en/"), wait_until="load", timeout=15000)
        assert page.locator("body").get_attribute("data-md-color-scheme") == "default"

        page.locator("label[for='__palette_1']").click()
        page.wait_for_function(
            "() => document.body.getAttribute('data-md-color-scheme') === 'slate'",
            timeout=5000,
        )

        page.locator("label[for='__palette_0']").click()
        page.wait_for_function(
            "() => document.body.getAttribute('data-md-color-scheme') === 'default'",
            timeout=5000,
        )
    finally:
        context.close()


@pytest.mark.parametrize("lang", LOCALES)
def test_custom_assets_load_on_locales(browser, site_server, lang):
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    responses = []
    page.on("response", lambda r: responses.append((r.status, r.url)))
    try:
        page.goto(site_server.url(f"/{lang}/"), wait_until="load", timeout=15000)
        assert any(
            status == 200 and url.endswith("/assets/stylesheets/extra.css")
            for status, url in responses
        )
        assert any(
            status == 200 and url.endswith("/assets/javascripts/extra.js")
            for status, url in responses
        )
    finally:
        context.close()


def test_key_pages_load_without_page_errors(browser, site_server):
    paths = (
        "/pt/",
        "/en/",
        "/es/",
        "/en/standards/",
        "/en/development-tools/",
        "/en/guides/",
        "/en/guides/tv3.0-architecture/",
        "/en/gingancl/",
        "/en/gingancl/handbook/media/",
        "/en/gingahtml5/",
    )
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    try:
        for path in paths:
            page_errors = []
            on_error = lambda err: page_errors.append(str(err))
            page.on("pageerror", on_error)
            response = page.goto(
                site_server.url(path),
                wait_until="domcontentloaded",
                timeout=15000,
            )
            page.remove_listener("pageerror", on_error)
            assert response is not None
            assert response.status == 200
            assert page.locator("h1").count() >= 1
            assert page_errors == []
    finally:
        context.close()


def test_sidebar_sections_and_pinned_media_link_visible(browser, site_server):
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    try:
        page.goto(site_server.url("/en/"), wait_until="load", timeout=15000)
        tabs = page.locator("nav.md-tabs a.md-tabs__link")
        assert [tabs.nth(i).inner_text().strip() for i in range(tabs.count())] == [
            "Intro",
            "Ginga-NCL",
            "Ginga-HTML5",
            "NCL360",
        ]
        assert tabs.nth(3).get_attribute("href") == "https://multisens.com.br/ncl360/"
        assert page.locator('[data-md-component="header-topic"]').count() == 0
        title_box = page.locator(".md-header__title").bounding_box()
        tabs_box = page.locator(".md-header__inner .md-tabs__list").bounding_box()
        palette_box = page.locator("form.md-header__option").bounding_box()
        assert title_box is not None and title_box["width"] > 50
        assert tabs_box is not None and palette_box is not None
        gap_left = tabs_box["x"] - (title_box["x"] + title_box["width"])
        gap_right = palette_box["x"] - (tabs_box["x"] + tabs_box["width"])
        assert gap_left > 0 and gap_right > 0
        assert abs(gap_left - gap_right) <= 4

        sidebar = page.locator("nav.md-nav--primary")
        sidebar_text = sidebar.inner_text()
        expected_intro_order = (
            "Welcome",
            "Standards",
            "Development Tools",
            "Guides",
        )
        positions = [sidebar_text.index(label) for label in expected_intro_order]
        assert positions == sorted(positions)
        assert "Structure Elements" not in sidebar_text
        assert "TV 3.0 Architecture" not in sidebar_text

        tabs.nth(1).click()
        page.wait_for_url("**/en/gingancl/", timeout=10000)
        assert page.url.endswith("/en/gingancl/")
        assert page.locator("iframe.ginga-playground").count() == 1
        ncl_sidebar_text = sidebar.inner_text()
        assert "Overview" in ncl_sidebar_text
        assert "NCLua" in ncl_sidebar_text
        assert "Standards" not in ncl_sidebar_text

        structure_link = sidebar.locator(
            "a.md-nav__link", has_text="Structure Elements"
        ).first
        assert structure_link.is_visible()
        structure_link.click()
        page.wait_for_url("**/en/gingancl/handbook/media/", timeout=10000)
        assert page.url.endswith("/en/gingancl/handbook/media/")
        first_structure_link = sidebar.locator(
            "li.md-nav__item--active:not(.md-nav__item--section) nav.md-nav a.md-nav__link"
        ).first
        assert first_structure_link.inner_text().strip() == "<media>"
        assert first_structure_link.is_visible()

        layout_link = sidebar.locator(
            "a.md-nav__link", has_text="Layout Elements"
        ).first
        layout_link.click()
        page.wait_for_url("**/en/gingancl/handbook/region/", timeout=10000)
        assert page.url.endswith("/en/gingancl/handbook/region/")
        assert sidebar.locator("a.md-nav__link", has_text="<region>").first.is_visible()
        assert sidebar.locator("a.md-nav__link", has_text="<media>").count() == 0

        tabs.nth(2).click()
        page.wait_for_url("**/en/gingahtml5/", timeout=10000)
        assert page.url.endswith("/en/gingahtml5/")
        assert page.locator("iframe.ginga-playground").count() == 1
        html_sidebar_text = sidebar.inner_text()
        assert "Overview" in html_sidebar_text
        assert "CCWS Integration" in html_sidebar_text

        ccws_link = sidebar.locator("a.md-nav__link", has_text="CCWS Integration").first
        assert ccws_link.is_visible()
        ccws_link.click()
        page.wait_for_url("**/en/gingahtml5/ccws/", timeout=10000)
        assert page.url.endswith("/en/gingahtml5/ccws/")
        assert page.locator("iframe.ginga-playground").count() == 1

        tabs.nth(0).click()
        page.wait_for_url("**/en/", timeout=10000)
        guides_link = sidebar.locator("a.md-nav__link", has_text="Guides").first
        assert guides_link.is_visible()
        guides_link.click()
        page.wait_for_url("**/en/guides/", timeout=10000)
        assert "TV 3.0 Architecture" in page.locator("article").inner_text()

        page.goto(
            site_server.url("/en/guides/tv3.0-architecture/"),
            wait_until="load",
            timeout=15000,
        )
        arch_sidebar_text = page.locator("nav.md-nav--primary").inner_text()
        assert "Development Tools" in arch_sidebar_text
        assert "TV 3.0 Architecture" not in arch_sidebar_text
    finally:
        context.close()


def test_deploy_folder_script_validates_mount_and_invokes_rclone(monkeypatch, tmp_path):
    df = load_deploy_folder_module()
    assert df.deploy_folder("") == 1

    monkeypatch.setattr(df, "find_mount_dir", lambda p: None)
    assert df.deploy_folder(str(tmp_path)) == 1

    recorded_cmds = []
    monkeypatch.setattr(df, "find_mount_dir", lambda p: "/mnt/ftpes")
    monkeypatch.setattr(df, "get_fstype", lambda m: "fuse.rclone")

    def fake_run(cmd, **kwargs):
        recorded_cmds.append(cmd)
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    monkeypatch.setattr(df.subprocess, "run", fake_run)
    rc = df.deploy_folder("/mnt/ftpes/public_html", site_dir=tmp_path / "site")
    assert rc == 0
    assert len(recorded_cmds) == 1
    assert recorded_cmds[0][:2] == ["rclone", "sync"]
    assert "--size-only" in recorded_cmds[0]
    assert "--delete-after" in recorded_cmds[0]
    assert "--exclude" not in recorded_cmds[0]
    assert "/gingaf" not in recorded_cmds[0]
    assert recorded_cmds[0][3] == "/mnt/ftpes/public_html"

    monkeypatch.setattr(df, "find_mount_dir", lambda p: None)
    rc_remote = df.deploy_folder("telemidia:public_html_ginga", site_dir=tmp_path / "site")
    assert rc_remote == 0
    assert len(recorded_cmds) == 2
    assert recorded_cmds[1][:2] == ["rclone", "sync"]
    assert recorded_cmds[1][3] == "telemidia:public_html_ginga"


def test_no_legacy_dokuwiki_markup_or_broken_syntax_tables():
    for md_file in sorted(DOCS_DIR.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        assert "<nowiki>" not in text, f"Legacy <nowiki> found in {md_file}"
        assert '<"' not in text, f"Legacy DokuWiki <\"...\"> found in {md_file}"
        for line in text.splitlines():
            if line.startswith("|"):
                assert not re.search(r"\|\s+\|\s*$", line), (
                    f"Empty trailing table column in {md_file}: {line}"
                )
        assert "Jogador NCL" not in text, f"Mistranslation in {md_file}"
        assert "jugadores de la NCL" not in text, f"Mistranslation in {md_file}"
        assert "imóvel de um nó" not in text, f"Mistranslation in {md_file}"

    en_ncl = (DOCS_DIR / "en" / "gingancl" / "index.md").read_text(encoding="utf-8")
    assert "NCL 4.0" in en_ncl
    assert "ABNT NBR 15606-2:2023" in en_ncl
    assert "Automatic Scheduling of Hypermedia Documents with Elastic Times" in en_ncl
    assert "Elastic Time Computations for Hypermedia Documents" in en_ncl
    assert "Validating Hypermedia Documents: a Timed Automata Approach" in en_ncl

    for lang in LOCALES:
        nclua_dir = DOCS_DIR / lang / "gingancl" / "nclua"
        nclua_index = nclua_dir / "index.md"
        nclua_event = nclua_dir / "event.md"
        nclua_canvas = nclua_dir / "canvas.md"
        nclua_tutorial = nclua_dir / "tutorial.md"
        for path in (nclua_index, nclua_event, nclua_canvas, nclua_tutorial):
            assert path.is_file()
        assert "settings" in nclua_index.read_text(encoding="utf-8")
        assert "event.register" in nclua_event.read_text(encoding="utf-8")
        assert "canvas:drawRect" in nclua_canvas.read_text(encoding="utf-8")


def test_makefile_deploy_and_analytics_targets():
    proc = subprocess.run(
        ["make", "-n", "deploy", "GINGA_ORG_DEPLOY=/tmp/dummy"],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "zensical build" in proc.stdout
    assert "pytest" in proc.stdout
    assert "check_external_links.py" in proc.stdout
    assert "deploy_folder.py" in proc.stdout
    assert proc.stdout.index("zensical build") < proc.stdout.index("pytest")
    assert proc.stdout.index("pytest") < proc.stdout.index("check_external_links.py")
    assert proc.stdout.index("check_external_links.py") < proc.stdout.index("deploy_folder.py")

    proc_analytics = subprocess.run(
        ["make", "-n", "analytics"],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_analytics.returncode == 0, proc_analytics.stderr
    assert "analytics.google.com" in proc_analytics.stdout

    proc_links = subprocess.run(
        ["make", "-n", "check-links"],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc_links.returncode == 0, proc_links.stderr
    assert "check_external_links.py" in proc_links.stdout


def test_seo_metadata_social_card_robots_and_404(built_site):
    for card_path in (
        DOCS_DIR / "assets" / "social-card.png",
        built_site / "assets" / "social-card.png",
    ):
        assert card_path.is_file()
        header = card_path.read_bytes()[:24]
        assert header[:8] == b"\x89PNG\r\n\x1a\n"
        width, height = struct.unpack(">II", header[16:24])
        assert (width, height) == (1200, 630)

    robots = (built_site / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap: https://ginga.org.br/sitemap.xml" in robots

    html_404 = (built_site / "404.html").read_text(encoding="utf-8")
    assert len(html_404.splitlines()) < 1000
    assert "ginga-404" in html_404

    locale_map = {"pt": "pt_BR", "en": "en_US", "es": "es_ES"}
    sample_pages = ("", "guides/tv3.0-architecture/", "gingancl/handbook/media/")
    for lang in LOCALES:
        for rel in sample_pages:
            html_path = (
                built_site / lang / rel / "index.html"
                if rel
                else built_site / lang / "index.html"
            )
            html = html_path.read_text(encoding="utf-8")
            assert "&amp;lt;" not in html
            assert f'property="og:locale" content="{locale_map[lang]}"' in html
            assert 'property="og:image" content="https://ginga.org.br/assets/social-card.png"' in html
            assert 'name="twitter:card" content="summary_large_image"' in html
            assert f'href="https://ginga.org.br/pt/{rel}" hreflang="pt"' in html
            assert f'href="https://ginga.org.br/en/{rel}" hreflang="en"' in html
            assert f'href="https://ginga.org.br/es/{rel}" hreflang="es"' in html
            assert f'href="https://ginga.org.br/en/{rel}" hreflang="x-default"' in html

            ld_blocks = re.findall(
                r'<script type="application/ld\+json">(.*?)</script>', html, re.S
            )
            assert len(ld_blocks) == 1
            ld_data = json.loads(ld_blocks[0])
            assert ld_data["@context"] == "https://schema.org"
            assert ld_data["inLanguage"] == lang
            if rel == "":
                assert ld_data["@type"] == "WebSite"
            else:
                assert ld_data["@type"] == "TechArticle"
                if "handbook/media" in rel:
                    assert "<media>" in ld_data["headline"]


def test_glossary_covers_all_abbreviations_and_is_searchable(built_site, browser, site_server):
    abbr_lines = [
        line.strip()
        for line in (ROOT_DIR / "includes" / "abbreviations_pt.md")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip().startswith("*[")
    ]
    acronyms = [line.split("]:", 1)[0][2:] for line in abbr_lines]
    assert len(acronyms) >= 90

    for lang in LOCALES:
        glossary_md = DOCS_DIR / lang / "glossary.md"
        assert glossary_md.is_file()
        glossary_text = glossary_md.read_text(encoding="utf-8")
        for acronym in acronyms:
            assert f"**{acronym}**" in glossary_text, (
                f"Missing acronym {acronym} in {glossary_md}"
            )
        assert (built_site / lang / "glossary" / "index.html").is_file()

    search_data = json.loads((built_site / "search.json").read_text(encoding="utf-8"))
    items = search_data.get("items", [])
    for lang in LOCALES:
        glossary_text_combined = " ".join(
            (item.get("text") or "")
            for item in items
            if (item.get("location") or "").startswith(f"{lang}/glossary/")
        )
        for term in (
            "Physical Layer Pipe",
            "Layered Division Multiplexing",
            "Transmitter IDentification",
        ):
            assert term in glossary_text_combined

    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    try:
        for lang in LOCALES:
            page_errors = []
            on_err = lambda err: page_errors.append(str(err))
            page.on("pageerror", on_err)
            resp = page.goto(
                site_server.url(f"/{lang}/glossary/"),
                wait_until="load",
                timeout=15000,
            )
            page.remove_listener("pageerror", on_err)
            assert resp is not None and resp.status == 200
            assert page_errors == []
    finally:
        context.close()


def test_dark_mode_diagrams_and_mobile_viewport_layout(browser, site_server):
    extra_css = (DOCS_DIR / "assets" / "stylesheets" / "extra.css").read_text(encoding="utf-8")
    assert ".subsystem-grid" not in extra_css
    assert ":focus-visible" in extra_css

    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    try:
        for path, selector in (
            ("/en/gingancl/handbook/causalconnector/", "svg.ginga-diagram--state-machine"),
            ("/en/gingancl/handbook/region/", "svg.ginga-diagram--region"),
            ("/en/", 'img[src$="ginga.gif"]'),
        ):
            page_errors = []
            on_err = lambda err: page_errors.append(str(err))
            page.on("pageerror", on_err)
            page.goto(site_server.url(path), wait_until="load", timeout=15000)
            page.evaluate("() => document.body.setAttribute('data-md-color-scheme', 'slate')")
            el = page.locator(selector).first
            assert el.is_visible()
            box = el.bounding_box()
            assert box is not None and box["width"] > 100 and box["height"] > 80
            page.remove_listener("pageerror", on_err)
            assert page_errors == []
    finally:
        context.close()

    mobile_context = browser.new_context(viewport={"width": 375, "height": 812})
    mobile_page = mobile_context.new_page()
    try:
        for path in ("/en/standards/", "/en/gingancl/handbook/property/"):
            page_errors = []
            on_err = lambda err: page_errors.append(str(err))
            mobile_page.on("pageerror", on_err)
            mobile_page.goto(site_server.url(path), wait_until="load", timeout=15000)
            overflow = mobile_page.evaluate(
                "() => document.documentElement.scrollWidth - document.documentElement.clientWidth"
            )
            mobile_page.remove_listener("pageerror", on_err)
            assert overflow <= 2, f"Horizontal overflow on {path}: {overflow}px"
            assert page_errors == []
    finally:
        mobile_context.close()


@pytest.mark.parametrize("lang", LOCALES)
def test_tv30_architecture_interactive_controls(browser, site_server, lang):
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    page_errors = []
    page.on("pageerror", lambda err: page_errors.append(str(err)))
    try:
        page.goto(
            site_server.url(f"/{lang}/guides/tv3.0-architecture/"),
            wait_until="load",
            timeout=15000,
        )
        card = page.locator("#fig1 button.blk").first
        assert card.is_visible()
        card.click()

        next_btn = page.locator('button.icon[data-k="next"]').first
        if next_btn.count() > 0:
            next_btn.click()

        sig_btn = page.locator(".sigchips button").first
        if sig_btn.count() > 0:
            sig_btn.click()
            assert page.locator("#sigDetail").inner_text().strip() != ""

        assert page_errors == []
    finally:
        context.close()


def test_cookie_consent_gates_google_analytics_across_locales(browser, site_server):
    expected_labels = {
        "pt": ("Consentimento de cookies", "Alterar configurações de cookies"),
        "en": ("Cookie consent", "Change cookie settings"),
        "es": ("Consentimiento de cookies", "Cambiar configuración de cookies"),
    }

    for lang, (heading_text, footer_text) in expected_labels.items():
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        gtag_requests = []

        def intercept_gtm(route):
            gtag_requests.append(route.request.url)
            route.fulfill(status=200, content_type="application/javascript", body="")

        context.route("https://www.googletagmanager.com/**", intercept_gtm)
        page = context.new_page()
        try:
            page.goto(site_server.url(f"/{lang}/"), wait_until="load", timeout=15000)
            page.wait_for_timeout(400)
            assert gtag_requests == []
            assert footer_text in page.locator("footer a[href='#__consent']").inner_text()
            banner = page.locator("aside.md-consent__inner")
            banner.wait_for(state="visible", timeout=5000)
            assert heading_text in banner.inner_text()

            with page.expect_navigation(wait_until="load", timeout=15000):
                banner.locator("button[type='reset']").click()
            page.wait_for_timeout(300)
            assert gtag_requests == []

            page.locator("footer a[href='#__consent']").click()
            banner.wait_for(state="visible", timeout=5000)
            banner.locator("label[for='__settings']").click()
            banner.locator("input[name='analytics']").check(force=True)
            with page.expect_navigation(wait_until="load", timeout=15000):
                banner.locator("button[type='submit']").click()
            page.wait_for_function(
                "() => Array.from(document.scripts).some(s => (s.src || '').includes('G-3QDMBCTMZ0'))",
                timeout=5000,
            )
            assert any("G-3QDMBCTMZ0" in url for url in gtag_requests)
        finally:
            context.close()


def test_external_link_checker_offline(tmp_path):
    script_path = ROOT_DIR / "scripts" / "check_external_links.py"
    spec = importlib.util.spec_from_file_location("check_external_links", script_path)
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)

    class FixtureHandler(http.server.BaseHTTPRequestHandler):
        def do_HEAD(self):
            if self.path == "/ok":
                self.send_response(200)
                self.end_headers()
            elif self.path == "/redirect":
                self.send_response(301)
                self.send_header("Location", "/ok")
                self.end_headers()
            elif self.path == "/get-only":
                self.send_response(405)
                self.end_headers()
            else:
                self.send_response(404)
                self.end_headers()

        def do_GET(self):
            if self.path in ("/ok", "/get-only"):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"ok")
            elif self.path == "/redirect":
                self.send_response(301)
                self.send_header("Location", "/ok")
                self.end_headers()
            else:
                self.send_response(404)
                self.end_headers()

        def log_message(self, format, *args):
            pass

    class ReusableServer(socketserver.TCPServer):
        allow_reuse_address = True

    with ReusableServer(("127.0.0.1", 0), FixtureHandler) as srv:
        port = srv.server_address[1]
        thread = threading.Thread(target=srv.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{port}"
        try:
            ok_site = tmp_path / "ok_site"
            ok_site.mkdir()
            (ok_site / "index.html").write_text(
                f'<a href="{base}/ok">ok</a>'
                f'<a href="{base}/redirect">redir</a>'
                f'<a href="{base}/get-only">get</a>'
                f'<a href="http://www.ncl.org.br/NCL3.0/EDTVProfile">ns</a>'
                f'<iframe src="https://ginga.org.br/gingaf/playground/?app={base}/ok"></iframe>'
                f"<iframe src=\"/gingaf/playground/?config={{controls:'playOnly',app:'{base}/redirect'}}\"></iframe>",
                encoding="utf-8",
            )
            urls = checker.collect_external_urls(ok_site)
            assert "http://www.ncl.org.br/NCL3.0/EDTVProfile" not in urls
            assert f"{base}/ok" in urls
            assert f"{base}/get-only" in urls
            assert checker.main(["--site-dir", str(ok_site), "--retries", "0"]) == 0

            bad_site = tmp_path / "bad_site"
            bad_site.mkdir()
            (bad_site / "index.html").write_text(
                f'<a href="{base}/missing">missing</a>',
                encoding="utf-8",
            )
            assert checker.main(["--site-dir", str(bad_site), "--retries", "0"]) == 1
        finally:
            srv.shutdown()
