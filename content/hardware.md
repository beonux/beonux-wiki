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
site_url: "https://docs.beonux.com/"
form_origin: "https://docs.beonux.com"
name: "Beonux Wiki"
short_name: "Beonux Wiki"
version_label: "v0.0.1"
author: "Beonux Project"
label_version: "Release notes for Beonux 0.0.1"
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
find_close: "Close"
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
side_hardware: "PCs and Macs"
side_manuals: "Manuals"
side_arch: "Updates"
side_ai: "Local AI and search"
side_security: "Security and SSH"
side_trouble: "Fix common issues"
side_build: "Build from source"
side_changes: "Release notes"
footer_note: "Beonux pairs fast CachyOS builds with safe A/B updates, Niri, and local AI."
copyright: "Code under MIT or Apache-2.0."
screenshot_alt: "A laptop and a larger display side by side, both running Beonux"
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
slug_manuals: "manuals"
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
cur_hardware: " aria-current=\"page\""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Beonux on Your PC or Mac | Beonux Wiki"
description: "See how Beonux handles AMD Ryzen, sharp screens and Wi-Fi, and what to know before you try it on an Intel Mac with a T2 chip."
keywords: "intel mac linux, apple t2, amd zen 4, iwd wifi"
translation_key: "hardware"
headline: "Beonux on your computer"
lead: "Beonux is tested in virtual machines so far. This page says what to expect on a real Mac or PC."
crumb: "PCs and Macs"
group_label: "Desktop and hardware"
toc_1: "PCs with Intel or AMD"
toc_1_id: "pcs-with-intel-or-amd"
toc_2: "Intel Macs with a T2 chip"
toc_2_id: "intel-macs-with-a-t2-chip"
toc_3: "Sharp Retina and 4K screens"
toc_3_id: "sharp-retina-and-4k-screens"
toc_4: "Connect Wi-Fi with iwd"
toc_4_id: "connect-wi-fi-with-iwd"
prev_href: "/apps/"
prev_label: "Apps and containers"
next_href: "/manuals/"
next_label: "Manuals"
md_url: "/hardware.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/hardware.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/manuals/mac/"
related_1_label: "Mac app"
related_2_href: "/installation/"
related_2_label: "Install Beonux"
related_3_href: "/manuals/settings/"
related_3_label: "System Settings"
---

## PCs with Intel or AMD

There is one Beonux file for all of them. Your PC needs an Intel Core processor from 2013 or later, or an AMD Ryzen. The drivers for Intel and AMD graphics are inside. NVIDIA cards are not supported yet.

Nobody has installed Beonux on the disk of a real PC yet. Start from the USB stick first, and try your own screen, sound and Wi-Fi.

## Intel Macs with a T2 chip

Nobody has tried Beonux on one of these Macs yet. Keep macOS, and try Beonux from a USB stick before you install anything.

Many Macs from 2018 to 2020 have Apple’s T2 chip. As it comes, it starts only macOS and Windows. You change that once:

1. Start the Mac while you hold **Cmd + R**, and enter your macOS password.
2. In the menu bar, open **Utilities**, then **Startup Security Utility**.
3. Choose **No Security**, and allow booting from external media.
4. Restart, hold **Option**, and choose the USB stick.

**What No Security means:** your Mac no longer checks what starts, and that includes macOS. Somebody with your Mac in hand could start another system on it.

**To undo it:** open the same window, choose **Full Security** and disallow external media. macOS starts as before, and Beonux no longer does. Apple explains [each setting](https://support.apple.com/en-gb/102522).

Wi-Fi needs files that belong to Apple. A [small script](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) copies them from your macOS to the USB stick, so run it before you erase macOS. The speakers may sound wrong, and Touch ID does not work. Keep a USB keyboard and mouse at hand.

## Sharp Retina and 4K screens

The startup screen loads `@2x` art on screens at or above `2200×1350`. The **b** mark then stays sharp on Retina and 4K screens. You can set per-screen scale in `~/.config/niri/config.kdl`.

## Connect Wi-Fi with iwd

Click the Wi-Fi tile in the Control Centre (**Super + Alt + Space**) to join a network. From Terminal, you can also use `iwctl`:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```
