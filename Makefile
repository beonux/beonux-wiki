.PHONY: search build check test clean

export PYTHONDONTWRITEBYTECODE := 1
export PYTHONPYCACHEPREFIX := /tmp/beonux-wiki-pycache

search:
	@python3 tools/build_search.py

build: search
	@ssg build -f ssg.toml
	@mkdir -p public/images public/assets
	@cp -a images/. public/images/
	@cp -a assets/docs-search.js assets/search-en.json public/assets/
	@cp -a assets/marks public/assets/
	@cp -a assets/_root/. public/
	@cp CNAME public/CNAME

check:
	@python3 scripts/check-readme.py
	@python3 tools/build_search.py --check
	@python3 -c 'import tomllib; tomllib.load(open("ssg.toml", "rb"))'
	@test "$$(cat CNAME)" = "wiki.beonux.com"
	@echo "[check] beonux-wiki source checks passed."

test: check
	@python3 -m unittest discover -s tests -v
	@if command -v ssg >/dev/null 2>&1; then \
		$(MAKE) build >/dev/null && \
		test -f public/index.html && \
		test -f public/installation/index.html && \
		test -f public/architecture/index.html && \
		test -f public/ai-search/index.html && \
		test -f public/hardware/index.html && \
		test -f public/security/index.html && \
		test -f public/assets/search-en.json && \
		test -f public/llms.txt && \
		test -f public/sitemap.xml && \
		test -f public/robots.txt && \
		echo "[test] ssg full build verified (wiki.beonux.com)."; \
	fi
	@echo "[test] beonux-wiki tests passed."

clean:
	@rm -rf public
