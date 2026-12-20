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
cur_apps: " aria-current=\"page\""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Apps, AppImage & Distrobox | Beonux Wiki"
description: "Installing desktop applications via AppImage in ~/Applications, full pacman and AUR workflows inside Distrobox, systemd-sysext overlays, and Claude Squad multi-agent orchestration."
keywords: "appimage linux, distrobox aur, systemd-sysext, claude-squad, podman beonux"
translation_key: "apps"
headline: "Apps, AppImage & Distrobox"
lead: "Install desktop apps cleanly with AppImage, run full Arch pacman and AUR toolchains in Distrobox, layer optional extensions with systemd-sysext, and orchestrate coding agents with Claude Squad."
crumb: "Apps, AppImage & Distrobox"
group_label: "Desktop & hardware"
toc_1: "Desktop apps: AppImage-first"
toc_1_id: "desktop-apps-appimage-first"
toc_2: "Pacman and AUR via Distrobox"
toc_2_id: "pacman-and-aur-via-distrobox"
toc_3: "System extensions (systemd-sysext)"
toc_3_id: "system-extensions-systemd-sysext"
toc_4: "Multi-agent terminal workflows (Claude Squad)"
toc_4_id: "multi-agent-terminal-workflows-claude-squad"
prev_href: "/configuration/"
prev_label: "Kernel & system tuning"
next_href: "/hardware/"
next_label: "Hardware (Apple T2 & Zen 4)"
md_url: "/apps.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/apps.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/ai-search/"
related_2_label: "Offline AI & system search"
related_3_href: "/architecture/"
related_3_label: "Immutable A/B & recovery"
---

## Desktop apps: AppImage-first

Because `/usr` is read-only EROFS + `dm-verity`, Beonux adopts an **AppImage-first** model for desktop applications:

- Zero Flatpak runtime lock-in or portal friction.
- Native XDG directories (`~/.config`, `~/.local/share`) work directly.
- Both `fuse2` and `fuse3` are pre-installed, and `~/Applications` is provisioned automatically on first login.

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR via Distrobox

Need full Arch `pacman`, `paru`, or AUR build toolchains without mutating the verified host OS? Create a persistent container in your home directory using **Distrobox** and **Podman**:

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev

# Inside the container, pacman and AUR helpers work normally:
sudo pacman -Syu base-devel git
distrobox-export --app code
```

Your `$HOME` is shared seamlessly, and upgrading or rolling back Beonux OS never wipes your Distrobox containers.

## System extensions (`systemd-sysext`)

Optional signed OS extensions (such as virtualization stacks, gaming extras, or specialized toolchains) can be placed in `/var/lib/extensions/` and merged cleanly over `/usr` without rebuilding the base image or breaking A/B slot sync:

```bash
systemd-sysext status
sudo systemd-sysext refresh
```

## Multi-agent terminal workflows (Claude Squad)

Beonux bundles **Claude Squad** (`claude-squad`) alongside `tmux` and `git` so developers can orchestrate multiple interactive AI coding CLIs in parallel right from Kitty:

- Every worker task gets its own isolated `git worktree`, branch, and `tmux` session.
- Pre-configured environment variables (`95-beonux-ai-env.sh`) point `OPENAI_API_BASE` and `BEONUX_AI_ENDPOINT` at your local offline `127.0.0.1:11434/v1` server by default.
- Works with Claude Code, Codex, Gemini CLI, Aider, or local OpenAI-compatible CLIs via `-p`:

```bash
claude-squad
claude-squad -p "aider --model openai/local"
```
