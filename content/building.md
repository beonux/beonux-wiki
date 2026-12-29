---
language: "en"
lang_code: "EN"
lang_change: "Change language"
site_path: "/"
locale_path: "/"
base_path: "/"
home_rel: ""
en_current: " aria-current=\"true\""
fr_current: ""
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
label_credits: "Photo credits"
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
find_answer_note: "Quoted from Beonux Wiki. Runs in your browser."
find_sources: "Sources"
find_none: "No section matches. Try fewer or simpler words."
find_no_answer: "No direct match. Read the closest guides below."
find_count: "{n} sections found"
find_hint: "Enter to open, Esc to close"
find_loading: "Loading wiki index"
nav_home: "Home"
nav_start: "Install"
nav_guides: "Guides"
nav_concepts: "How it works"
nav_ref: "Reference"
nav_changes: "Releases"
grp_start: "Get started"
grp_guides: "Desktop and hardware"
grp_concepts: "How it works"
grp_ref: "Help and source"
side_install: "Install Beonux"
side_quickstart: "First steps"
side_config: "Speed and tuning"
side_apps: "Apps and containers"
side_hardware: "Mac and Zen 4"
side_arch: "Updates"
side_ai: "Local AI and search"
side_security: "Security and SSH"
side_trouble: "Fix common issues"
side_build: "Build from source"
side_changes: "Release notes"
footer_note: "Beonux OS pairs fast CachyOS builds with safe A/B updates, scrolling windows, and local AI."
copyright: "Code under MIT or Apache-2.0."
screenshot_alt: "Beonux OS boot and desktop screen."
issues_href: "https://github.com/beonux/beonux-wiki/issues"
licence_href: "https://github.com/beonux/beonux-wiki/blob/main/LICENSE"
security_href: "https://github.com/beonux/beonux-wiki/blob/main/SECURITY.md"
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
title: "Build from Source | Beonux Wiki"
description: "Build Beonux from source: get the repositories, make the system image and the Live ISO, and run the tests on your own machine."
keywords: "build beonux, mkosi, buildiso.sh, archiso, open source"
translation_key: "building"
headline: "Build from source"
lead: "Every part of Beonux lives in open GitHub repos. Build disk images or Live ISOs on your own machine."
crumb: "Build from source"
group_label: "Help and source"
toc_1: "Explore the repos"
toc_1_id: "explore-the-repos"
toc_2: "Build the OS disk image"
toc_2_id: "build-the-os-disk-image"
toc_3: "Build the Live ISO"
toc_3_id: "build-the-live-iso"
toc_4: "Run automated tests"
toc_4_id: "run-automated-tests"
prev_href: "/troubleshooting/"
prev_label: "Fix common issues"
next_href: "/changelog/"
next_label: "Release notes"
md_url: "/building.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/building.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/architecture/"
related_2_label: "Updates"
related_3_href: "/ai-search/"
related_3_label: "Local AI and search"
---

## Explore the repos

We split Beonux into clear, small repos under `github.com/beonux` so anyone can read, test, and send fixes fast.

| Repo | What it builds |
| --- | --- |
| `beonux-core` | `mkosi` EROFS + `dm-verity` OS images |
| `beonux-iso` | Live USB ISO builder (`buildiso.sh`) |
| `beonux-calamares` | Guided desktop installer configs and Dusk theme |
| `beonux-settings` | System Settings, one app for every setting |
| `beonux-ai` | The offline assistant, off until you turn it on |
| `beonux-plymouth` | Dusk and Porcelain centered `b` boot splash |
| `beonux-upgrade` | Rust A/B update and recovery tool |
| `beonux-recovery` | EFI recovery tools for boot slots and snapshots |
| `beonux-decisions` | Rules for updates and rollback, with proofs |
| `beonux-shell` | Beonux Shell |
| `beonux-makiniri` | The scrolling window manager |
| `beonux-icons` | Plain `b` logo and Dusk/Porcelain icons |
| `beonux-fonts` | Beonux Sans and the language fonts |
| `beonux.github.io` | Main site (`beonux.com`) |
| `beonux-wiki` | This handbook (`wiki.beonux.com`) |
| `beonux-press` | Press kit and launch guide |
| `.github` | Org profile and standards |

## Build the OS disk image

Clone `beonux-core`, pull the shell and icon assets, run the checks, and build with `mkosi`:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-core.git
cd beonux-core
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Build the Live ISO

Install `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools`, and `grub` on an Arch or CachyOS host, then run:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Run automated tests

Every Beonux repo supports `make test`. It checks syntax, runs unit tests, and stages installs into a temp folder without touching your host.
