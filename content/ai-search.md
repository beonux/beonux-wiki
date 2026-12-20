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
cur_ai: " aria-current=\"page\""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Offline AI & System Search | Beonux Wiki"
description: "Local-first offline AI assistant (beonux-assist), SQLite FTS5 system-wide search (beonux-search), .aiignore privacy controls, Shift+Tab Zsh widget, and Super+Space BeonuxAI."
keywords: "beonux-assist, beonux-search, sqlite fts5, llama.cpp linux, qwen2.5-1.5b, shift+tab zsh"
translation_key: "ai-search"
headline: "Offline AI & system search"
lead: "Ask for help on your own machine with zero cloud telemetry, share one SQLite FTS5 search index across desktop and terminal, and control exactly what the assistant can read."
crumb: "Offline AI & system search"
group_label: "Architecture & AI"
toc_1: "Enabling the local LLM"
toc_1_id: "enabling-the-local-llm"
toc_2: "Super+Space BeonuxAI launcher"
toc_2_id: "superspace-beonuxai-launcher"
toc_3: "Shift+Tab terminal suggestions"
toc_3_id: "shifttab-terminal-suggestions"
toc_4: "Shared SQLite FTS5 search & privacy"
toc_4_id: "shared-sqlite-fts5-search-privacy"
prev_href: "/architecture/"
prev_label: "Immutable A/B & recovery"
next_href: "/security/"
next_label: "Security & PQC SSH"
md_url: "/ai-search.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/ai-search.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/quickstart/"
related_2_label: "First steps & shortcuts"
related_3_href: "/apps/"
related_3_label: "Apps, AppImage & Distrobox"
---

## Enabling the local LLM

Beonux ships `llama.cpp` (`llama-server`) and the `beonux-ai.service` user unit pre-wired to listen **strictly on `127.0.0.1:11434`** (never exposed to the network).

To download the default **Qwen2.5-1.5B-Instruct (Q4_K_M)** model on demand with full SHA-256 verification (`6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`) and start `beonux-ai.service`:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the Live ISO or installed application launcher (`beonux-ai-setup.desktop`). Even without a GGUF model downloaded, `beonux-assist` answers core Beonux OS questions instantly from its built-in offline knowledge base.

## Super+Space BeonuxAI launcher

Press **Super + Space** to open the Beonux Shell Spotlight-style launcher:

- Type an app name or filename for instant results from `beonux-search`.
- Prefix a query with `?` (or select **BeonuxAI**) to ask your local offline assistant without opening a browser.

## Shift+Tab terminal suggestions

In any Zsh session (configured via `/etc/zsh/beonux-shift-tab.zsh`):

1. Type a partial command (for example `distrobox` or `beonux-upgrade`).
2. Press **Shift + Tab**.
3. Inline command suggestions appear below your prompt, each with a concise explanation.
4. **Nothing executes until you press Enter**, and standard **Tab** completion stays untouched.

## Shared SQLite FTS5 search & privacy

`beonux-search` maintains one fast SQLite FTS5 index at `~/.local/share/beonux/search.db` shared by Files, Beonux Shell, Kitty, and `beonux-assist`:

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Private"
```

Sensitive paths (`.ssh/`, `.gnupg/`, `.config/beonux/secrets/`, `*.key`, `*.pem`, `*.kdbx`, `.env`) are excluded by default via `~/.aiignore` and `~/.config/beonux/ai-policy.json`.
