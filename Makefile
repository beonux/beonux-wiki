.PHONY: manuals search build check test clean

export PYTHONDONTWRITEBYTECODE := 1
export PYTHONPYCACHEPREFIX := /tmp/beonux-wiki-pycache

manuals:
	@python3 tools/manuals.py

search: manuals
	@python3 tools/build_search.py

build: search
	@cat styles/*.css > _layouts/styles.css
	@ssg build -f ssg.toml
	@mkdir -p public/images public/assets
	@cp -a images/. public/images/
	@cp -a assets/docs-search.js assets/search-en.json assets/search-fr.json public/assets/
	@cp -a assets/marks public/assets/
	@cp -a assets/_root/. public/
	@cp CNAME public/CNAME
	@python3 tools/finish_site.py public
	@python3 tools/name_tables.py public
	@python3 tools/french_spaces.py public
	@python3 tools/prepare_publishing.py public

check: manuals
	@python3 scripts/check-diagrams.py
	@python3 scripts/check-readme.py
	@python3 scripts/check-name.py
	@python3 scripts/check_names.py
	@# A copied manual leads to the files of its own repository. `tools/manuals.py ask` looks for them there, in CI.
	@python3 -I scripts/check_links.py --except content --except assets/_root --except data/manuals
	@python3 -I scripts/check_form.py --except content --except assets --except faq
	@python3 -I scripts/check_snippets.py
	@python3 -I scripts/check_spelling.py
	@python3 -I scripts/check_complexity.py
	@python3 -I scripts/check_js.py
	@python3 -I scripts/check_versions.py
	@python3 -I scripts/check_dependencies.py
	@python3 scripts/check_keys.py
	@python3 scripts/check_image.py
	@python3 tools/build_search.py --check
	@python3 -c 'import tomllib; tomllib.load(open("ssg.toml", "rb"))'
	@test "$$(cat CNAME)" = "docs.beonux.com"
	@echo "[check] beonux-wiki source checks passed."

# The tests read the built pages, so the build comes first.
test: check
	@if command -v ssg >/dev/null 2>&1; then $(MAKE) build >/dev/null; fi
	@python3 -m unittest discover -s tests -v
	@if command -v ssg >/dev/null 2>&1; then \
		test -f public/index.html && \
		python3 -I scripts/check_page_links.py public && \
		test -f public/installation/index.html && \
		test -f public/architecture/index.html && \
		test -f public/ai-search/index.html && \
		test -f public/hardware/index.html && \
		test -f public/security/index.html && \
		test -f public/assets/search-en.json && \
		test -f public/assets/search-fr.json && \
		test -f public/fr/index.html && \
		test -f public/llms.txt && \
		test -f public/sitemap.xml && \
		test -f public/robots.txt && \
		python3 scripts/check-readability-and-layout.py --public public --kept docs/QUALITY-BASELINE.md && \
		python3 scripts/check_touch.py public && \
		python3 scripts/check_fit.py public && \
		echo "[test] ssg full build and EN/FR readability + browser gate verified (docs.beonux.com)."; \
	fi
	@echo "[test] beonux-wiki tests passed."

# Not part of check: the pictures go online with the release.
.PHONY: live-pictures
live-pictures: build
	@python3 tools/live_pictures.py public

# Write the report on every page again, after a change of its words.
.PHONY: quality
quality: build
	@python3 scripts/check-readability-and-layout.py --public public --baseline docs/QUALITY-BASELINE.md

clean:
	@rm -rf public

.PHONY: bench
bench:
	@python3 scripts/bench.py

.PHONY: coverage
coverage: build
	@python3 scripts/coverage.py
	@python3 scripts/browser_coverage.py

.PHONY: telemetry
telemetry:
	@python3 scripts/observability.py

.PHONY: sbom
sbom:
	@python3 scripts/sbom.py --verify

# Every file of a release, made twice and compared. It sends nothing.
.PHONY: release
release:
	@python3 scripts/release.py try

.PHONY: licences
licences:
	@reuse lint --quiet
