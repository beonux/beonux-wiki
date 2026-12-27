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
nav_concepts: "Core"
nav_ref: "Reference"
nav_changes: "Releases"
grp_start: "Get started"
grp_guides: "Desktop and hardware"
grp_concepts: "Core and local AI"
grp_ref: "Help and source"
side_install: "Install Beonux"
side_quickstart: "First steps"
side_config: "Speed and tuning"
side_apps: "Apps and containers"
side_hardware: "Mac and Zen 4"
side_arch: "Safe A/B updates"
side_ai: "Local AI and search"
side_security: "Security and SSH"
side_trouble: "Fix common issues"
side_build: "Build from source"
side_changes: "Release notes"
footer_note: "Beonux OS pairs fast CachyOS builds with safe A/B updates, Niri, and local AI."
copyright: "© 2026 Sebastien Rousseau and Beonux Contributors. MIT Licence."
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
cur_install: " aria-current=\"page\""
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Install Beonux | Beonux Wiki"
description: "Check hardware needs, verify the ISO hash, flash a USB stick, and install Beonux OS."
keywords: "install beonux, live usb, ventoy, rufus, calamares"
translation_key: "install"
headline: "Install Beonux"
lead: "Boot Beonux live from a USB stick without changing your disk, then install in minutes."
crumb: "Install Beonux"
group_label: "Get started"
toc_1: "What you need"
toc_1_id: "what-you-need"
toc_2: "Check the ISO hash"
toc_2_id: "check-the-iso-hash"
toc_3: "Flash a USB stick"
toc_3_id: "flash-a-usb-stick"
toc_4: "Boot the live desktop"
toc_4_id: "boot-the-live-desktop"
toc_5: "Run the installer"
toc_5_id: "run-the-installer"
prev_href: "/"
prev_label: "Home"
next_href: "/quickstart/"
next_label: "First steps"
md_url: "/installation.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/installation.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/configuration/"
related_1_label: "Speed and tuning"
related_2_href: "/hardware/"
related_2_label: "Mac and Zen 4"
related_3_href: "/troubleshooting/"
related_3_label: "Fix common issues"
---

## What you need

Install Beonux on real hardware for best speed and clean GPU drivers. You need at least 3 GB of RAM, 30 GB of disk space, and an 8 GB USB drive. For daily work, use 8 GB of RAM and a 50 GB SSD or NVMe drive.

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell or newer; Intel Macs are not tested yet) | AMD Ryzen Zen 4 (`znver4`) or newer Intel |
| RAM | 3 GB | 8 GB or more |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 8 GB USB 3.0 | 16 GB USB 3.0 |
| Network | Internet for online install | Wired LAN or Wi-Fi |

## Check the ISO hash

Find your CPU tier on [Beonux ISO releases](https://github.com/beonux/beonux-iso/releases) once the release is available. Download the ISO and its .sha256 and .sig files. Confirm the public key fingerprint with the project through an independent channel. From the matching beonux-iso checkout, run the following command.

```bash
iso=beonux-desktop-0.0.1-x86_64-beonux-v3.iso
key=/path/to/trusted-release.pub
./scripts/verify-iso.sh "$iso" --pubkey "$key"
```

## Flash a USB stick

Identify the USB stick by its size and model. Replace /dev/sdX with the whole USB device. Writing the ISO erases that stick.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh --iso "$iso" --device /dev/sdX --pubkey "$key"
```

## Boot the live desktop

Select the USB stick in the UEFI boot menu. On an Intel Mac, hold Option at startup. Close the installer window to try the keyboard, display, sound and network. Leave internal volumes unmounted.

## Run the installer

Back up the destination disk first. Inspect the hardware, then start the guided installer. Check the drive name before confirming that you want to erase it.

```bash
beonux-install --detect
sudo beonux-install
```
