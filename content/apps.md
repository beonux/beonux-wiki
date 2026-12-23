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
cur_apps: " aria-current=\"page\""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Apps and Containers | Beonux Wiki"
description: "Run AppImages in ~/Applications, use pacman and AUR in Distrobox, add sysext layers, and run Claude Squad."
keywords: "appimage, distrobox, aur, sysext, claude-squad"
translation_key: "apps"
headline: "Apps and containers"
lead: "Run AppImages right from your home folder, use AUR in Distrobox, and manage coding agents in Kitty."
crumb: "Apps and containers"
group_label: "Desktop and hardware"
toc_1: "Desktop apps with AppImage"
toc_1_id: "desktop-apps-with-appimage"
toc_2: "Pacman and AUR in Distrobox"
toc_2_id: "pacman-and-aur-in-distrobox"
toc_3: "Add system layers with sysext"
toc_3_id: "add-system-layers-with-sysext"
toc_4: "Run coding agents with Claude Squad"
toc_4_id: "run-coding-agents-with-claude-squad"
prev_href: "/configuration/"
prev_label: "Speed and tuning"
next_href: "/hardware/"
next_label: "Mac and Zen 4"
md_url: "/apps.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/apps.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/architecture/"
related_1_label: "Safe A/B updates"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/building/"
related_3_label: "Build from source"
---

## Desktop apps with AppImage

Beonux keeps `/usr` read-only, so desktop apps run best as AppImages. Each AppImage brings its own libs and saves your data in normal XDG folders.

Both `fuse2` and `fuse3` come pre-installed. Drop any `.AppImage` file into `~/Applications`, mark it runnable, and launch it:

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR in Distrobox

Need full Arch `pacman` or AUR tools? Create an Arch box inside your home folder with Distrobox and Podman. Your host OS stays clean and safe.

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev
sudo pacman -Syu base-devel git
distrobox-export --app code
```

OS updates and rollbacks never touch your Distrobox setups or home files.

## Add system layers with sysext

Power users can drop signed OS add-on images into `/var/lib/extensions/`. Run `systemd-sysext` to merge them over `/usr` without rebuilding the base OS.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```

## Run coding agents with Claude Squad

Beonux includes `claude-squad`, `tmux`, and `git` out of the box. You can run many coding CLIs at once from one clean terminal view.

Each task gets its own Git branch, folder (`git worktree`), and `tmux` session. Agents edit code in parallel without clashing. By default, Beonux points local AI variables to `127.0.0.1:11434/v1`.

```bash
claude-squad
claude-squad -p "aider --model openai/local"
```
