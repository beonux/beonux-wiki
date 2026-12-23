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
title: "Fix Common Issues | Beonux Wiki"
description: "Read boot logs, roll back an update, fix blank screens, and reset desktop configs cleanly."
keywords: "troubleshooting, journalctl, rollback, nomodeset, reset config"
translation_key: "troubleshooting"
headline: "Fix common issues"
lead: "Check boot logs, roll back a broken slot, fix display glitches, or reset your desktop files fast."
crumb: "Fix common issues"
group_label: "Help and source"
toc_1: "Read boot error logs"
toc_1_id: "read-boot-error-logs"
toc_2: "Boot your last good slot"
toc_2_id: "boot-your-last-good-slot"
toc_3: "Fix a blank screen"
toc_3_id: "fix-a-blank-screen"
toc_4: "Reset your desktop settings"
toc_4_id: "reset-your-desktop-settings"
prev_href: "/security/"
prev_label: "Security and SSH"
next_href: "/building/"
next_label: "Build from source"
md_url: "/troubleshooting.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/troubleshooting.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/architecture/"
related_1_label: "Safe A/B updates"
related_2_href: "/installation/"
related_2_label: "Install Beonux"
related_3_href: "/quickstart/"
related_3_label: "First steps"
---

## Read boot error logs

Press **Esc** during the boot splash to watch live startup lines. After you log in, check failed units and boot errors in Kitty:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Boot your last good slot

Hold **Space** at power-on to open the `systemd-boot` menu. Pick your last working Beonux entry or **Beonux Recovery**. Once logged in, pin that slot:

```bash
beonux-upgrade slots
sudo beonux-upgrade rollback
```

## Fix a blank screen

On the Live USB, pick **Beonux Live (Safe graphics)** if the screen stays dark. On a 2019 MacBook Air, always pick the **Apple Intel T2** entry so Mac drivers load.

Check GPU devices and shell logs with:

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
