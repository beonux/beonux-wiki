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
cur_ai: " aria-current=\"page\""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Local AI and Search | Beonux Wiki"
description: "Open apps with Super + Space, get command hints in the terminal, and turn on an assistant that runs on your own PC."
keywords: "beonux-assist, beonux-search, sqlite fts5, qwen2.5, shift+tab"
translation_key: "ai-search"
headline: "Ask and find, on your own PC"
lead: "Beonux has an assistant, but it waits for you. You download it yourself, and it reads your files only if you allow it."
crumb: "Local AI and search"
group_label: "How it works"
toc_1: "Turn on the local model"
toc_1_id: "turn-on-the-local-model"
toc_2: "Ask with Super + Space"
toc_2_id: "ask-with-super-space"
toc_3: "Use Shift + Tab in Zsh"
toc_3_id: "use-shift-tab-in-zsh"
toc_4: "Control search and privacy"
toc_4_id: "control-search-and-privacy"
prev_href: "/architecture/"
prev_label: "Updates"
next_href: "/security/"
next_label: "Security and SSH"
md_url: "/ai-search.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/ai-search.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/installation/"
related_1_label: "Install Beonux"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/quickstart/"
related_3_label: "First steps"
---

## Turn on the local model

The assistant is off until you set it up. Its model runs on your own computer, with `llama.cpp`.

This command downloads the **Qwen2.5-1.5B-Instruct** model, checks it with SHA-256 and starts the service:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the launcher when you start from the USB stick. Even before you download a model, `beonux-assist` answers core OS questions from its built-in guide.

The model runs under your own account, not as a system service. It has no network port, so other computers cannot reach it. It answers through one private file, in a folder only your account can open.

Five minutes after your last question, the model leaves the memory. Your next question brings it back.

## Ask with Super + Space

Press **Super + Space** anywhere on your desktop. Type the name of an app to open it. Start with `?` to ask your local assistant a question without opening a browser.

The same `?` finds your files too, once you allow it. Open System Settings, then **Beonux AI**, and turn on **Read your files**. Until then, no file is read.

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

Search reads no file until you allow it. Even then it leaves out hidden folders, `~/.ssh`, `~/.gnupg`, and files that end in `.key`, `.pem` or `.kdbx`. To leave out more, write their names in a file called `.aiignore` in your home folder.
