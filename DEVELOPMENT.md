# Development (beonux-wiki)

Run `make test coverage bench` before pushing. CI runs the same, and `ruff check .` with `ruff format --check .`. `make check` is the first part of `make test`, for a quick look.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).

## What the checks cover

CI runs every check on Ubuntu, and the tests on a Mac too. The result is a folder of files that is the same wherever it is made, and Cloudflare serves it. What differs between computers is the browser, so CI looks at each page in Chrome at several widths. No check looks at the pages in Firefox or Safari.

`scripts/check_complexity.py` measures the Python code. `scripts/check_js.py` holds the JavaScript to the same limits. It reads the language itself, because Node.js brings no program that does. Code that it cannot read is a fault.

## In a container

An editor that knows dev containers opens this repository with everything that `make build check release` needs. The image is Ubuntu 26.04, held by its checksum, and CI builds and uses it. The tests that look at the pages in a browser are not part of it, because Ubuntu has no Chromium package outside of Snap. CI runs them.
