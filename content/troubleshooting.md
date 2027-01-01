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
side_hardware: "Mac and Zen 4"
side_manuals: "Manuals"
side_arch: "Updates"
side_ai: "Local AI and search"
side_security: "Security and SSH"
side_trouble: "Fix common issues"
side_build: "Build from source"
side_changes: "Release notes"
footer_note: "Beonux pairs fast CachyOS builds with safe A/B updates, scrolling windows, and local AI."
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
cur_hardware: ""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: " aria-current=\"page\""
cur_build: ""
cur_changes: ""
title: "Fix Common Issues | Beonux Wiki"
description: "Fix a Beonux computer that will not start: read the boot log, return to the last good version, cure a blank screen or reset the desktop."
keywords: "troubleshooting, journalctl, rollback, nomodeset, reset config"
translation_key: "troubleshooting"
headline: "Something wrong? Start here."
lead: "Read what went wrong, go back to the version that worked, fix a dark screen or reset the desktop."
crumb: "Fix common issues"
group_label: "Help and source"
toc_1: "Read boot error logs"
toc_1_id: "read-boot-error-logs"
toc_2: "Start the version that worked"
toc_2_id: "start-the-version-that-worked"
toc_3: "Fix a blank screen"
toc_3_id: "fix-a-blank-screen"
toc_4: "Reset your desktop settings"
toc_4_id: "reset-your-desktop-settings"
prev_href: "/security/"
prev_label: "Security and SSH"
next_href: "/building/"
next_label: "Build from source"
md_url: "/troubleshooting.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/troubleshooting.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/quickstart/"
related_1_label: "First steps"
related_2_href: "/architecture/"
related_2_label: "Updates"
related_3_href: "/manuals/plymouth/"
related_3_label: "Beonux Plymouth"
---

## Read boot error logs

Press **Esc** during the boot splash to watch live startup lines. After you log in, check failed units and boot errors in Terminal:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Start the version that worked

Hold **Space** as the computer starts. A list opens: choose the previous version of Beonux. Once you have signed in, make that version the one that starts:

```bash
beonux-update --keep
```

## Fix a blank screen

If the screen stays dark after an update, [start the version that worked](#start-the-version-that-worked). If it was dark from the first start, try another port or cable for the screen. NVIDIA cards are not supported yet.

Can you open a terminal with **Super + Enter**? Then look for the graphics chip, and read what the desktop wrote:

```bash
ls -la /dev/dri
journalctl --user -u dms.service -b
```

## Reset your desktop settings

Beonux keeps clean defaults inside read-only `/usr/share/beonux`. Move any broken file aside and run the first-login script to get a fresh copy:

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
