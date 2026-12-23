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
cur_ai: " aria-current=\"page\""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Local AI and Search | Beonux Wiki"
description: "Use Super + Space BeonuxAI, Shift + Tab Zsh hints, SQLite FTS5 search, and SHA-256 verified local models."
keywords: "beonux-assist, beonux-search, sqlite fts5, qwen2.5, shift+tab"
translation_key: "ai-search"
headline: "Local AI and search"
lead: "Ask questions offline, search files and apps in one place, and control what the assistant can read."
crumb: "Local AI and search"
group_label: "Core and local AI"
toc_1: "Turn on the local model"
toc_1_id: "turn-on-the-local-model"
toc_2: "Use Super + Space BeonuxAI"
toc_2_id: "use-super-space-beonuxai"
toc_3: "Use Shift + Tab in Zsh"
toc_3_id: "use-shift-tab-in-zsh"
toc_4: "Control search and privacy"
toc_4_id: "control-search-and-privacy"
prev_href: "/architecture/"
prev_label: "Safe A/B updates"
next_href: "/security/"
next_label: "Security and SSH"
md_url: "/ai-search.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/ai-search.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/quickstart/"
related_1_label: "First steps"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/architecture/"
related_3_label: "Safe A/B updates"
---

## Turn on the local model

Beonux ships `llama.cpp` wired to `127.0.0.1:11434`. It only listens on your own machine and never talks to the web.

To fetch the default **Qwen2.5-1.5B-Instruct** model with a full SHA-256 check and start the local service, run:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the Live ISO launcher. Even before you download a model, `beonux-assist` answers core OS questions from its built-in guide.

## Use Super + Space BeonuxAI

Press **Super + Space** anywhere on your desktop. Type a file name or app name to jump right to it. Start with `?` to ask your local assistant a question without opening a browser.

## Use Shift + Tab in Zsh

In Kitty, type part of a command and press **Shift + Tab**. Beonux shows safe command ideas with short notes right under your prompt.

Nothing runs until you press **Enter**. Normal **Tab** file completion still works the same way.

## Control search and privacy

One SQLite FTS5 index at `~/.local/share/beonux/search.db` serves Files, the desktop, Kitty, and your assistant. You choose which folders stay private.

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Private"
```

By default, `~/.aiignore` hides `.ssh/`, `.gnupg/`, `*.key`, `*.pem`, `*.kdbx`, and `.env` files.
