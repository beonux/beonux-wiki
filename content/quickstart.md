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
cur_quickstart: " aria-current=\"page\""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "First Steps | Beonux Wiki"
description: "Sign in for the first time, learn the keyboard shortcuts, switch between light and dark, and check that your system is healthy."
keywords: "beonux shortcuts, scrolling windows, dusk porcelain"
translation_key: "quickstart"
headline: "First steps"
lead: "Your first ten minutes: sign in, move between windows and choose a light or dark look."
crumb: "First steps"
group_label: "Get started"
toc_1: "Your first sign-in"
toc_1_id: "your-first-sign-in"
toc_2: "Key desktop shortcuts"
toc_2_id: "key-desktop-shortcuts"
toc_3: "Switch Dusk and Porcelain"
toc_3_id: "switch-dusk-and-porcelain"
toc_4: "Run a quick health check"
toc_4_id: "run-a-quick-health-check"
prev_href: "/installation/"
prev_label: "Install Beonux"
next_href: "/configuration/"
next_label: "Speed and tuning"
md_url: "/quickstart.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/quickstart.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/troubleshooting/"
related_1_label: "Fix common issues"
related_2_href: "/hardware/"
related_2_label: "Mac and Zen 4"
related_3_href: "/changelog/"
related_3_label: "Release notes"
---

## Your first sign-in

At startup you see the **b** mark and a thin bar. Press **Esc** to read the startup messages instead.

When you sign in the first time, Beonux creates `~/Applications` and copies default configs for windows, shell, Kitty, and search. It never touches files you edit later. This first sign-in needs no network. When there is one, Beonux goes online for the time, updates and weather.

## Key desktop shortcuts

Your windows stand side by side in one long row. Open another and the rest keep their width.

| Keys | What it does |
| --- | --- |
| `Super + Space` | Open an app |
| `Super + Enter` | Open Kitty, the terminal |
| `Super + Alt + E` | Open Files |
| `Super + Alt + ←` or `→` | Go to the window on the left or right |
| `Ctrl + Super + Alt + ←` or `→` | Move the window left or right |
| `Super + Alt + R` | Change the width of the window |
| `Super + Alt + F` | Make the window as wide as the screen |
| `Super + Tab` | See every window at once |
| `Super + Alt + V` | See what you copied |
| `Super + Alt + I` | Read your notifications |
| `Super + Alt + Space` | Open the Control Centre |
| `Super + Shift + 4` | Take a picture of part of the screen |
| `Super + Q` | Close the window |
| `Super + Escape` | Lock the screen |
| `Shift + Tab` (in Zsh) | See command hints without running them |

Super is the Windows key on a PC keyboard and Command on a Mac keyboard.

## Switch Dusk and Porcelain

Prefer a dark screen at night? Press **Super + Alt + Space** to open the Control Centre. Open **Settings**, then **Appearance**, and pick **Dusk**. **Porcelain** is the light look.

## Run a quick health check

Press **Super + Enter** to open Kitty and run three fast checks:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A clean system shows your active boot slot, zero open ports, and `mlkem768x25519-sha256` at the front of SSH.
