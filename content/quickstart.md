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
title: "First Steps & Shortcuts | Beonux Wiki"
description: "First sign-in behaviour, Niri scrollable-tiling shortcuts, Dusk & Porcelain theme switching, and Beonux Shell basics."
keywords: "beonux shortcuts, niri keybindings, beonux shell, dusk porcelain theme"
translation_key: "quickstart"
headline: "First steps & shortcuts"
lead: "Learn the core Niri scrollable-tiling gestures, switch between Dusk and Porcelain, and verify your system posture on your very first sign-in."
crumb: "First steps & shortcuts"
group_label: "Get started"
toc_1: "What happens on first sign-in"
toc_1_id: "what-happens-on-first-sign-in"
toc_2: "Essential keyboard shortcuts"
toc_2_id: "essential-keyboard-shortcuts"
toc_3: "Switching Dusk and Porcelain"
toc_3_id: "switching-dusk-and-porcelain"
toc_4: "Verify your fresh installation"
toc_4_id: "verify-your-fresh-installation"
prev_href: "/installation/"
prev_label: "Installation guide"
next_href: "/configuration/"
next_label: "Kernel & system tuning"
md_url: "/quickstart.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/quickstart.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/ai-search/"
related_1_label: "Offline AI & system search"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/building/"
related_3_label: "Building from source"
---

## What happens on first sign-in

During boot, `beonux-plymouth` hides console clutter behind the centered plain **b** mark and a hairline progress bar (press **Esc** at any time for text boot logs). After you sign in through `greetd`, `beonux-first-login` runs once offline:

- Creates `~/Applications` for portable AppImages and `~/.local/share/beonux/models` for local AI weights.
- Seeds default configs for Niri, Beonux Shell, Kitty, Starship, Mise, Fontconfig, GTK, `~/.config/beonux/ai-policy.json`, and `~/.aiignore`.
- Never overwrites any file you have already customized, and makes **zero network requests**.

## Essential keyboard shortcuts

Niri arranges windows in an infinite horizontal strip so opening a new app never crushes your existing columns.

| Shortcut | Action |
| --- | --- |
| `Super + Space` | Open Beonux Shell Spotlight launcher & BeonuxAI |
| `Super + Enter` | Open Kitty terminal (Zsh + Starship + Rust CLI tools) |
| `Super + E` | Open Yazi file manager |
| `Super + H` / `Super + L` | Focus column left / right |
| `Super + Shift + H` / `L` | Move column left / right |
| `Super + Tab` | Open Niri workspace overview |
| `Super + A` | Open Beonux Shell Control Centre |
| `Super + Q` | Close focused window |
| `Shift + Tab` (in Zsh) | Inline offline AI command suggestions (never auto-executes) |

## Switching Dusk and Porcelain

Press **Super + A** to open the Control Centre, then open **Settings → Appearance → Theme & colors**. Choose **Dusk** (`#0d0d18`) for low-light focus or **Porcelain** (`#f7f6f2`) for bright daylight. Both themes pair with matching wallpapers and `beonux-icons`.

## Verify your fresh installation

Open Kitty (`Super + Enter`) and run:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A healthy default system reports active A/B slot status, **zero listening network ports**, and `mlkem768x25519-sha256` first in the SSH key-exchange list.
