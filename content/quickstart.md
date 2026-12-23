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
description: "Learn what runs on first sign-in, key Niri shortcuts, and how to switch Dusk and Porcelain themes."
keywords: "beonux shortcuts, niri keys, dusk porcelain"
translation_key: "quickstart"
headline: "First steps"
lead: "Sign in to a ready Niri desktop, learn nine quick shortcuts, and pick Dusk or Porcelain."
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
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/quickstart.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/troubleshooting/"
related_1_label: "Fix common issues"
related_2_href: "/ai-search/"
related_2_label: "Local AI and search"
related_3_href: "/changelog/"
related_3_label: "Release notes"
---

## Your first sign-in

At startup, Beonux shows a clean centered **b** mark with a slim bar. Press **Esc** any time to watch the boot text log instead.

When you sign in the first time, Beonux creates `~/Applications` and copies default configs for Niri, Shell, Kitty, and search. It never touches files you edit later. It also makes zero web calls at login.

## Key desktop shortcuts

Niri lines up your windows in a smooth strip from left to right. New windows open beside old ones, so nothing shrinks.

| Keys | What it does |
| --- | --- |
| `Super + Space` | Open search, app launcher, and BeonuxAI |
| `Super + Enter` | Open Kitty terminal |
| `Super + E` | Open Yazi files |
| `Super + H` / `L` | Move focus left or right |
| `Super + Shift + H` / `L` | Move the window left or right |
| `Super + Tab` | Show all open spaces |
| `Super + A` | Open the Control Centre |
| `Super + Q` | Close the current window |
| `Shift + Tab` (in Zsh) | Show command hints without running them |

## Switch Dusk and Porcelain

Press **Super + A** to open the Control Centre. Open **Settings**, then **Appearance**, then pick **Dusk** for dark rooms or **Porcelain** for daylight. Both modes swap wall art and icons right away.

## Run a quick health check

Press **Super + Enter** to open Kitty and run three fast checks:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A clean system shows your active boot slot, zero open ports, and `mlkem768x25519-sha256` at the front of SSH.
