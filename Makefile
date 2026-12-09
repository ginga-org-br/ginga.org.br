.PHONY: help deps test build build-diagrams build-playground update-gingaf check-links serve serve-local-gingaf zip deploy analytics clean

EXCALIDRAW_FILES := $(wildcard docs/assets/*.excalidraw)
define render-excalidraw
npx -y @excalidraw/cli render $(1) --out $(1:.excalidraw=.svg)
python scripts/apply_excalidraw_styles.py $(1) $(1:.excalidraw=.svg)

endef

CATALOG_URL ?= https://raw.githubusercontent.com/ginga-org-br/gingaf/refs/heads/main/examples/catalog.json
LOCAL_CATALOG ?= ../gingaf/examples/catalog.json
GINGAF_DIR ?= ../gingaf
GINGAF_CDN_PORT ?= 5174
PORT ?= 8000

help:
	@echo "Available Makefile targets:"
	@echo "  help             - Show this help message"
	@echo "  deps             - Setup project and install dependencies"
	@echo "  test             - Run unit tests"
	@echo "  build-diagrams   - Render Excalidraw diagrams in docs/assets to SVG"
	@echo "  build-playground - Generate NCL handbook playground embeds from catalog.json"
	@echo "  update-gingaf    - Update pinned @ginga-org-br/gingaf CDN version to latest npm release"
	@echo "  build            - Build the site"
	@echo "  check-links      - Verify external links and playground app URLs in built site"
	@echo "  serve              - Serve the site locally with a development server"
	@echo "  serve-local-gingaf - Build and serve site locally using local gingaf.min.js CDN"
	@echo "  zip              - Build and package site directory into site.zip"
	@echo "  deploy           - Build, test, check links, and deploy site via rclone"
	@echo "  analytics        - Open Google Analytics statistics in browser"
	@echo "  clean            - Cleanup built site and cache files"

deps:
	pip install zensical pytest playwright
	python -m playwright install chromium

test:
	python -m pytest

build-diagrams:
	$(foreach f,$(EXCALIDRAW_FILES),$(call render-excalidraw,$(f)))

build-playground:
	python scripts/build_playground.py --catalog-url "$(CATALOG_URL)" --local-catalog "$(LOCAL_CATALOG)"

update-gingaf:
	python scripts/update_gingaf.py $(if $(GINGAF_VERSION),--version "$(GINGAF_VERSION)")

build:
	python -m zensical build

check-links:
	python scripts/check_external_links.py

zip: build-playground build
	python -c "import shutil; shutil.make_archive('site', 'zip', 'site')"

deploy: build test check-links
	python scripts/deploy_folder.py "$(GINGA_ORG_DEPLOY)"

analytics:
	python -c "import tomllib, webbrowser; cfg = tomllib.load(open('zensical.toml', 'rb')); pid = cfg['project']['extra']['analytics']['property_id']; webbrowser.open(f'https://analytics.google.com/analytics/web/#/p{pid}/reports/intelligenthome')"

clean:
	rm -rf site/
	rm -rf .cache/
	rm -f site.zip

serve:
	python -m zensical serve -a 127.0.0.1:$(PORT)

serve-local-gingaf: build
	@python scripts/serve_local_gingaf.py --port $(PORT) --gingaf-dir "$(GINGAF_DIR)" --cdn-port $(GINGAF_CDN_PORT)
