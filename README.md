<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-wiki</h1>

<p align="center">
  Official Beonux OS documentation handbook compiled with <strong>ssg</strong> and the <strong>docs</strong> theme in Dusk &amp; Porcelain, served at <a href="https://wiki.beonux.com">wiki.beonux.com</a>.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-wiki/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-wiki/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-wiki/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-4349C8?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-wiki"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-wiki?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge" alt="License: MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/SSG-0d0d18.svg?style=for-the-badge&amp;logo=rust" alt="SSG" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="Beonux OS desktop documented in the official Beonux Wiki." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux-wiki ecosystem**

- [The beonux-wiki ecosystem](#the-beonux-wiki-ecosystem)

**Handbook reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux-wiki](#when-not-to-use-beonux-wiki)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

Clone the repository and build locally with `ssg` (via `mise`) and Python 3.11+:

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-wiki.git
cd beonux-wiki
make build
```

---

## Requirements

Building the static site requires `ssg` (`0.0.77+` via `mise`) and Python 3.11+ (standard library only, zero npm or Node dependencies).

---

## Quick Start

```sh
make test
python3 -m http.server 4174 --bind 127.0.0.1 --directory public
```

---

## The beonux-wiki ecosystem

Start with the [Beonux website](https://beonux.github.io/) for a desktop tour, or read the [live USB guide](https://github.com/beonux/beonux-iso/blob/main/docs/LIVE-ISO.md) to try it on your hardware.

| Area | Repository | What you’ll find |
| --- | --- | --- |
| Discover | [beonux.github.io](https://github.com/beonux/beonux.github.io) | Explore the website and see how the desktop works. |
| Discover | [beonux-wiki](https://github.com/beonux/beonux-wiki) | Read the handbook, from the first boot to troubleshooting. |
| Install | [beonux-iso](https://github.com/beonux/beonux-iso) | Build live USB media and try the desktop. |
| Install | [beonux-core](https://github.com/beonux/beonux-core) | Inspect the CachyOS image, CPU profiles and verified system files. |
| Install | [beonux-calamares](https://github.com/beonux/beonux-calamares) | Find the configuration and themes for the graphical installer. |
| Desktop | [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | See the Beonux boot splash. |
| Desktop | [beonux-shell](https://github.com/beonux/beonux-shell) | Explore the panel, launcher and controls for the niri desktop. |
| Desktop | [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | Follow the scrolling window manager: a Mac app today, and the start of our own for Beonux. |
| Desktop | [beonux-icons](https://github.com/beonux/beonux-icons) | Browse the icons for the Dusk and Porcelain themes. |
| Desktop | [beonux-fonts](https://github.com/beonux/beonux-fonts) | Get Beonux Sans, its terminal cut and the language fonts. |
| Desktop | [beonux-settings](https://github.com/beonux/beonux-settings) | Find the default shortcuts, terminal settings and session configuration. |
| Desktop | [beonux-ai](https://github.com/beonux/beonux-ai) | Meet the offline assistant, which is off until you turn it on. |
| System | [beonux-decisions](https://github.com/beonux/beonux-decisions) | Read the yes-or-no rules for updates and rollback, and their proofs. |
| Maintenance | [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Check for an update, try it once and choose which system to keep. |
| Maintenance | [beonux-recovery](https://github.com/beonux/beonux-recovery) | Inspect the EFI recovery tools for boot slots and Btrfs snapshots. |
| Project | [beonux-press](https://github.com/beonux/beonux-press) | Find screenshots, artwork and notes for reviewers. |
| Project | [.github](https://github.com/beonux/.github) | Visit the organization profile and find the community guidelines. |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Depth & Breadth | 11 handbook guides covering install, Apple T2, Zen 4, A/B, AI, and security | Included |
| Client-Side Search | BM25 + TF-IDF search index (`search-en.json`) with cited answers (`Ctrl+K`) | Included |
| AI & Agent Ready | Per-page Markdown copies, `llms.txt`, `llms-full.txt`, and structured JSON-LD | Included |
| Beonux Design | Dusk (`#0d0d18`) & Porcelain (`#f7f6f2`), plain `b` mark, subtle wallpapers | Included |

---

## Ecosystem comparison

| Site | Purpose | Theme |
| :--- | :---: | :---: |
| `wiki.beonux.com` (`beonux-wiki`) | Deep technical handbook & troubleshooting | `ssg` `docs` theme (Dusk & Porcelain) |
| `beonux.com` (`beonux.github.io`) | Product launch site, downloads, press kit | `ssg` `saas` theme (Dusk & Porcelain) |

See [the comparison](docs/COMPARISON.md).

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Full static build + search index | < 2 s | `ssg` + Python stdlib `build_search.py` |

See [verification notes](docs/BENCHMARKS.md).

---

## Features

### CachyOS-Wiki depth tailored to Beonux OS

Covers every workflow users need from bare-metal USB flashing and Apple Intel T2 setup to Btrfs `@ai_models` subvolumes, `beonux-upgrade` A/B rollbacks, AppImage + Distrobox + `systemd-sysext`, offline `Qwen2.5-1.5B` AI setup, and PQC SSH verification.

### Zero-telemetry browser search and `llms.txt`

[tools/build_search.py](tools/build_search.py) generates a compact BM25 search index (`assets/search-en.json`), Markdown mirrors of every guide, related-page recommendations, and `llms.txt` / `llms-full.txt` using Python's standard library alone.

---

## Configuration

Site settings live in [ssg.toml](ssg.toml), custom domain routing in [CNAME](CNAME) (`wiki.beonux.com`), and Beonux Dusk/Porcelain tokens in [_layouts/styles.css](_layouts/styles.css).

---

## Examples

Rebuild the search index after editing any Markdown file under `content/`:

```sh
make search
make test
```

---

## When not to use beonux-wiki

For marketing pages or journalist press assets, edit [beonux.github.io](https://github.com/beonux/beonux.github.io) or [beonux-press](https://github.com/beonux/beonux-press) instead.

---

## Development

```sh
make test
```

`make test` verifies README structure, confirms `assets/search-en.json` and `llms.txt` are fresh (`build_search.py --check`), validates `ssg.toml` and `CNAME`, runs [tests/test_wiki.py](tests/test_wiki.py), and compiles the full static site when `ssg` is available.

---

## Security

Strict same-origin Content Security Policy with zero external scripts, trackers, or third-party fonts. Report security issues via [SECURITY.md](SECURITY.md).

---

## Documentation

- [Installation guide](content/installation.md)
- [Immutable A/B & recovery](content/architecture.md)
- [Offline AI & system search](content/ai-search.md)
- [Hardware (Apple T2 & Zen 4)](content/hardware.md)

---

## Stability guarantees

Handbook URLs (`/installation/`, `/architecture/`, `/ai-search/`, `/hardware/`, `/security/`, `/apps/`, `/troubleshooting/`, `/building/`, `/changelog/`) remain stable across `0.0.x` previews.

---

## License

MIT — see [LICENSE](LICENSE).
