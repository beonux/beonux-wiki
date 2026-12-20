---
language: "en"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
home_rel: ""
site_url: "https://wiki.beonux.com/"
form_origin: "https://wiki.beonux.com"
name: "Beonux Wiki"
short_name: "Beonux Wiki"
version_label: "v0.0.1"
author: "Beonux Project"
label_version: "Release notes for Beonux OS 0.0.1"
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Porcelain"
label_theme_dark: "Dusk"
label_docs: "Handbook"
label_docs_nav: "Beonux Wiki sections"
label_footer_nav: "Handbook"
label_project: "Project"
label_crumbs: "Breadcrumb"
label_pager: "Previous and next page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_updated: "Updated"
label_edit: "Edit this page on GitHub"
label_report: "Report an issue"
label_licence: "Licence"
label_security: "Security"
label_copy: "Copy"
label_copied: "Copied"
label_copy_page: "Copy page"
label_copy_page_title: "Copy this page as Markdown"
label_view_md: "View as Markdown"
label_related: "Related pages"
label_ask: "Ask the wiki"
label_search: "Search the Beonux Wiki"
search_placeholder: "Search or ask Beonux Wiki"
find_results: "Sections"
find_answer: "Answer from Beonux Wiki"
find_answer_note: "Quoted directly from Beonux Wiki pages. Runs locally in your browser."
find_sources: "Sources"
find_none: "No section matches. Try fewer or different keywords."
find_no_answer: "No direct sentence match. The closest handbook sections are below."
find_count: "{n} sections found"
find_hint: "Enter to open, Esc to close"
find_loading: "Loading wiki index"
nav_home: "Home"
nav_start: "Install"
nav_guides: "Guides"
nav_concepts: "Architecture"
nav_ref: "Reference"
nav_changes: "Releases"
grp_start: "Get started"
grp_guides: "Desktop & hardware"
grp_concepts: "Architecture & AI"
grp_ref: "Reference & support"
side_install: "Installation guide"
side_quickstart: "First steps & shortcuts"
side_config: "Kernel & system tuning"
side_apps: "Apps, AppImage & Distrobox"
side_hardware: "Hardware (Apple T2 & Zen 4)"
side_arch: "Immutable A/B & recovery"
side_ai: "Offline AI & system search"
side_security: "Security & PQC SSH"
side_trouble: "Troubleshooting & recovery"
side_build: "Building from source"
side_changes: "Release notes"
footer_note: "Beonux OS combines CachyOS CPU-tuned performance with an immutable EROFS + dm-verity A/B core, Niri + Beonux Shell, and offline local AI."
copyright: "© 2026 Sebastien Rousseau & Beonux Contributors. MIT Licence."
screenshot_alt: "Beonux OS Dusk boot and desktop interface."
issues_href: "https://github.com/beonux/beonux-wiki/issues"
licence_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/LICENSE"
security_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/SECURITY.md"
date: "2026-12-20"
date_label: "20 December 2026"
slug_install: "installation"
slug_quickstart: "quickstart"
slug_config: "configuration"
slug_apps: "apps"
slug_hardware: "hardware"
slug_arch: "architecture"
slug_ai: "ai-search"
slug_security: "security"
slug_trouble: "troubleshooting"
slug_build: "building"
slug_changes: "changelog"
cur_install: ""
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: " aria-current=\"page\""
cur_changes: ""
title: "Building from Source | Beonux Wiki"
description: "How to build Beonux OS images (beonux-src), Live ISOs (beonux-iso), settings, Plymouth themes, Calamares, and beonux-upgrade from source."
keywords: "build beonux from source, mkosi, buildiso.sh, archiso, beonux-src, beonux-iso"
translation_key: "building"
headline: "Building from source"
lead: "Every component of Beonux OS is open source across 12 modular repositories under github.com/beonux."
crumb: "Building from source"
group_label: "Reference & support"
toc_1: "Repository map"
toc_1_id: "repository-map"
toc_2: "Building the immutable OS image"
toc_2_id: "building-the-immutable-os-image"
toc_3: "Building the Live ISO"
toc_3_id: "building-the-live-iso"
toc_4: "Running repository test suites"
toc_4_id: "running-repository-test-suites"
prev_href: "/troubleshooting/"
prev_label: "Troubleshooting & recovery"
next_href: "/changelog/"
next_label: "Release notes"
md_url: "/building.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/building.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/quickstart/"
related_2_label: "First steps & shortcuts"
related_3_href: "/installation/"
related_3_label: "Installation guide"
---

## Repository map

| Repository | Responsibility |
| --- | --- |
| `beonux/beonux-src` | `mkosi` immutable EROFS + `dm-verity` image builder (`x86-64-v3`, `znver4`) |
| `beonux/beonux-iso` | Archiso Live ISO builder (`sudo ./buildiso.sh -p desktop -v -w`) & `beonux-install` |
| `beonux/beonux-calamares` | Guided Calamares installer configs, Dusk branding, and CPU/T2 detection |
| `beonux/beonux-settings` | System tuning (`sysctl`, `udev`, `zram`, `ntpd-rs`), Niri/Shell defaults, AI tools |
| `beonux/beonux-plymouth` | Apple-inspired Dusk & Porcelain Plymouth boot themes |
| `beonux/beonux-upgrade` | Zero-dependency Rust A/B update, health-check, and recovery CLI |
| `beonux/beonux-shell` | Dusk & Porcelain desktop shell + `BeonuxAI` Spotlight plugin |
| `beonux/beonux-icons` | Canonical plain `b` mark and Dusk/Porcelain icon themes |
| `beonux/beonux.github.io` | Marketing site (`beonux.com`) |
| `beonux/beonux-wiki` | This handbook (`wiki.beonux.com`) |
| `beonux/beonux-press` | Press kit, reviewer's guide, and launch artefacts |
| `beonux/.github` | Organization profile and shared standards |

## Building the immutable OS image

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-src.git
cd beonux-src
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Building the Live ISO

Install `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools`, and `grub` on an Arch/CachyOS host, then run:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Running repository test suites

Every Beonux repository exposes a standard `make test` target that runs syntax checks, structural validators, unit tests, and staged `DESTDIR` install verification without touching your host system.
