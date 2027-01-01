<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-wiki</h1>

<p align="center">
  The handbook of Beonux, in English and French, for <a href="https://docs.beonux.com/">docs.beonux.com</a>: try it, install it, look after it and repair it.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-wiki/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-wiki/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-wiki"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-393D8F?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-wiki"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-wiki?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19079"><img src="https://img.shields.io/cii/percentage/19079?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg?style=for-the-badge" alt="License: MIT OR Apache-2.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/ssg%200.0.77-93450a.svg?style=for-the-badge&amp;logo=rust" alt="ssg 0.0.77" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="The Beonux desktop: the launcher and the control centre open, then the look changes from dark to light. Recorded before Beonux had its own window manager." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): clone the source
- [Requirements](#requirements): the tools that build the handbook
- [Quick Start](#quick-start): test it and open it on your computer

**The beonux-wiki ecosystem**

- [The beonux-wiki ecosystem](#the-beonux-wiki-ecosystem): every Beonux repository and what it is for

**Website reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what the handbook offers today
- [Ecosystem comparison](#ecosystem-comparison): which Beonux site answers which question
- [Benchmarks](#benchmarks): what is checked, and on what
- [Features](#features): the guides, the search and the copies for assistants
- [Configuration](#configuration): where to change what
- [Examples](#examples): change a guide and check it

**Operational**

- [When not to use beonux-wiki](#when-not-to-use-beonux-wiki): what belongs somewhere else
- [Development](#development): the commands, one by one
- [Security](#security): what a page may load, and how to report a problem
- [Documentation](#documentation): the guides and how the site is built
- [Stability guarantees](#stability-guarantees): what may still change
- [License](#license)

---

## Install

```sh
git clone https://github.com/beonux/beonux-wiki.git
cd beonux-wiki
```

---

## Requirements

- Git and Make
- Python 3.12 or newer, with its standard library only
- [`ssg`](https://crates.io/crates/ssg) 0.0.77, the site generator (`cargo install ssg --locked --version 0.0.77`)
- Google Chrome or Chromium, for the checks that open every page

---

## Quick Start

```sh
make test
python3 -m http.server 8001 --directory public --bind 127.0.0.1
```

Open [the local handbook](http://127.0.0.1:8001/). Stop the server with Ctrl + C.

---

## The beonux-wiki ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Guides | Ten guides and a list of changes, in English and French | In the source |
| Manuals | One page for each of 24 apps and parts, in English, taken from its own repository | In the source |
| Search | Finds a passage and shows the page it comes from | In the source |
| Copies for assistants | Each guide as plain Markdown, and `llms.txt` | In the source |
| Look | Light and dark, following the computer | In the source |
| Publication | docs.beonux.com | Waits for the signed image |

---

## Ecosystem comparison

Three websites, one question each.

| Project | Question | For | Address |
| :--- | :---: | :---: | :---: |
| **beonux-wiki** | How do I do it? | People who use it | docs.beonux.com |
| beonux.github.io | What is Beonux? | Everyone | beonux.com |
| beonux-press | What can I print? | Journalists and reviewers | media.beonux.com |

See [`docs/COMPARISON.md`](docs/COMPARISON.md) for more on the two sites.

---

## Benchmarks

The table shows what the checks cover. No speed of Beonux itself is claimed here.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Pages that pass the layout and reading check | All, or the check fails | `make test` |
| Controls wide and high enough for a finger | All, or the check fails | Phone and tablet sizes in Chrome |
| Python lines run by the tests | All, or the check fails | `make coverage` |

See [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md) for how to measure it and for earlier results.

---

## Features

### Guides in the order you need them

Start with the [quick start](content/quickstart.md) and the [installation guide](content/installation.md). Then come [settings and shortcuts](content/configuration.md), [apps](content/apps.md), [hardware](content/hardware.md) and [troubleshooting](content/troubleshooting.md).

### Search that stays on the page

The search index is a file of the site. It is searched in your browser, so your words are not sent to a search service. Press Ctrl + K, or Command + K on a Mac: it opens like the launcher of Beonux, and Enter goes to the best place.

### One text, several forms

[`tools/build_search.py`](tools/build_search.py) makes the search index, the plain copies of the guides and `llms.txt` from the same Markdown. A copy that is out of date stops the check.

---

## Configuration

| Change | File |
| :--- | :--- |
| Name, address and languages of the site | [`ssg.toml`](ssg.toml) |
| Text of a guide | [`content/`](content/index.md), and [`content/fr/`](content/fr/index.md) for French |
| Look | [`styles/`](styles) |
| Address of the handbook | [`CNAME`](CNAME) |

`public/` and `assets/_root/` are made by the build. Do not edit them.

---

## Examples

Change a guide in [`content/`](content/index.md) and its French version. Then bring the search up to date and test:

```sh
make search
make test
```

---

## When not to use beonux-wiki

- To install Beonux: the image and its installer are in [beonux-core](https://github.com/beonux/beonux-core).
- To change the pages of beonux.com: they are in [beonux.github.io](https://github.com/beonux/beonux.github.io).
- For pictures and facts to print: see [beonux-press](https://github.com/beonux/beonux-press).

---

## Development

```sh
make search     # bring the search index and the copies up to date
make build      # write the site into public/
make check      # check the sources, without a browser
make test       # check, run the tests, build and check every page
make coverage   # fail when a line of a program is not run by a test
make quality    # write the quality report again, after a change of the words
```

Shell scripts and the programs in `scripts/browser/` are not measured by `make coverage`.

---

## Security

A page may run programs and load styles and fonts from the site itself only. The opening pictures and film come from cloudcdn.pro. There is no tracking script.

Report vulnerabilities according to [`SECURITY.md`](SECURITY.md). Keep the details out of public issues.

---

## Documentation

- [Installation](content/installation.md)
- [Updates and going back](content/architecture.md)
- [The assistant and search](content/ai-search.md)
- [Hardware](content/hardware.md)
- [Architecture of the site](docs/ARCHITECTURE.md)
- [Runbook](docs/RUNBOOK.md)
- [Contributing](CONTRIBUTING.md)
- [What comes from other people](docs/DEPENDENCIES.md)
- [Check who signed it](docs/VERIFYING.md)

---

## Stability guarantees

Version 0.0.1 is in preparation. The site is published when the signed Beonux image is ready, and it has no date yet. We mean to keep the addresses of the guides as they are now.

---

## License

Our own work in this repository is under [MIT or Apache-2.0](LICENSE), at your option. The [Beonux Icons licence](https://github.com/beonux/beonux-icons/blob/main/LICENSE) sets the terms of the artwork. The manuals of some apps are under GPL-3.0-or-later, like the apps, and say so in their first lines. Work by others keeps its own notice.
