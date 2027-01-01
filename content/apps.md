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
side_hardware: "PCs and Macs"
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
cur_apps: " aria-current=\"page\""
cur_hardware: ""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Apps and Containers | Beonux Wiki"
description: "Install apps on Beonux from Bazaar, run AppImages, use pacman and the AUR inside Distrobox, and learn which older apps will not open."
keywords: "appimage, distrobox, aur, sysext"
translation_key: "apps"
headline: "Apps and containers"
lead: "Get most apps from the store. For the others, use one file, or an Arch box of their own."
crumb: "Apps and containers"
group_label: "Desktop and hardware"
toc_1: "Desktop apps with AppImage"
toc_1_id: "desktop-apps-with-appimage"
toc_2: "Pacman and AUR in Distrobox"
toc_2_id: "pacman-and-aur-in-distrobox"
toc_3: "Apps that need X11"
toc_3_id: "apps-that-need-x11"
toc_4: "Add system layers with sysext"
toc_4_id: "add-system-layers-with-sysext"
prev_href: "/configuration/"
prev_label: "Speed and tuning"
next_href: "/hardware/"
next_label: "PCs and Macs"
md_url: "/apps.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/apps.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/manuals/settings/"
related_2_label: "System Settings"
related_3_href: "/architecture/"
related_3_label: "Updates"
---

## Desktop apps with AppImage

For most apps, open **Bazaar**, the app store, and search by name. It installs them from Flathub.

AppImages are the other way, since Beonux keeps `/usr` read-only. Each AppImage brings its own libs and saves your data in normal XDG folders.

Both `fuse2` and `fuse3` come pre-installed. Drop any `.AppImage` file into `~/Applications`, mark it runnable, and launch it:

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR in Distrobox

Need full Arch `pacman` or AUR tools? Create an Arch box inside your home folder with Distrobox and Podman. The system around it stays as it was.

```bash
distrobox create --name dev --image docker.io/library/archlinux:latest
distrobox enter dev
```

Your terminal is now in the box. Install your tools there. The last line puts the editor Code into your launcher:

```bash
sudo pacman -Syu base-devel git code
distrobox-export --app code
```

OS updates never touch your Distrobox setups or home files.

## Apps that need X11

Beonux leaves out X11, an older display system. Steam and other apps that need it won’t open, whichever way you install them.

## Add system layers with sysext

Power users can drop signed OS add-on images into `/var/lib/extensions/`. Run `systemd-sysext` to merge them over `/usr` without rebuilding the base OS.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
