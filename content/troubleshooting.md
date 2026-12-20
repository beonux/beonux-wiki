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
cur_trouble: " aria-current=\"page\""
cur_build: ""
cur_changes: ""
title: "Troubleshooting & Recovery | Beonux Wiki"
description: "Diagnosing boot issues, rolling back A/B slots, inspecting boot logs, safe graphics mode, and resetting user desktop defaults."
keywords: "beonux troubleshooting, rollback, journalctl, nomodeset, reset config"
translation_key: "troubleshooting"
headline: "Troubleshooting & recovery"
lead: "Step-by-step recovery procedures for boot failures, graphics issues, Wi-Fi setup, and resetting user desktop settings."
crumb: "Troubleshooting & recovery"
group_label: "Reference & support"
toc_1: "Inspecting current-boot errors"
toc_1_id: "inspecting-current-boot-errors"
toc_2: "Rolling back an OS update"
toc_2_id: "rolling-back-an-os-update"
toc_3: "Graphics and display issues"
toc_3_id: "graphics-and-display-issues"
toc_4: "Resetting desktop defaults safely"
toc_4_id: "resetting-desktop-defaults-safely"
prev_href: "/security/"
prev_label: "Security & PQC SSH"
next_href: "/building/"
next_label: "Building from source"
md_url: "/troubleshooting.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/troubleshooting.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/architecture/"
related_1_label: "Immutable A/B & recovery"
related_2_href: "/installation/"
related_2_label: "Installation guide"
related_3_href: "/hardware/"
related_3_label: "Hardware (Apple T2 & Zen 4)"
---

## Inspecting current-boot errors

Press **Esc** during the Plymouth splash screen to view live systemd startup logs, or run from Kitty / TTY:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Rolling back an OS update

If a new OS update fails health checks, `systemd-boot` automatically falls back after 3 failed attempts. To roll back manually:

1. Hold **Space** during power-on to open the `systemd-boot` menu and pick the previous versioned UKI or **Beonux Recovery**.
2. Once booted, inspect slots and pin the previous slot with:

```bash
beonux-upgrade slots
sudo beonux-upgrade rollback
```

## Graphics and display issues

- On Live USB boot, select **Beonux OS Live (Safe graphics / nomodeset)** if the display stays black.
- On Apple Intel T2 MacBooks, always select **Beonux OS Live (Apple Intel T2)** so `apple-bce` and T2 PCI quirks load cleanly.
- Check active DRM devices with `ls -la /dev/dri` and compositor logs with `journalctl --user -u dms.service -b`.

## Resetting desktop defaults safely

Because `/usr/share/beonux` holds pristine read-only defaults and `beonux-first-login` only copies missing files, resetting any single component is as simple as moving your user file aside and re-running the seeder:

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
