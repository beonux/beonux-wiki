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
cur_arch: " aria-current=\"page\""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Safe A/B Updates | Beonux Wiki"
description: "How read-only EROFS + dm-verity, dual A/B slots, Btrfs /home, and automatic rollbacks work."
keywords: "erofs, dm-verity, a/b updates, beonux-upgrade, rollback, btrfs"
translation_key: "architecture"
headline: "Safe A/B updates"
lead: "Beonux locks your core OS read-only, installs updates into a spare slot, and rolls back if boot fails."
crumb: "Safe A/B updates"
group_label: "Core and local AI"
toc_1: "How the disk splits data"
toc_1_id: "how-the-disk-splits-data"
toc_2: "Run an atomic update"
toc_2_id: "run-an-atomic-update"
toc_3: "Roll back a bad boot"
toc_3_id: "roll-back-a-bad-boot"
toc_4: "Refresh the recovery slot"
toc_4_id: "refresh-the-recovery-slot"
prev_href: "/hardware/"
prev_label: "Mac and Zen 4"
next_href: "/ai-search/"
next_label: "Local AI and search"
md_url: "/architecture.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/architecture.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/troubleshooting/"
related_1_label: "Fix common issues"
related_2_href: "/apps/"
related_2_label: "Apps and containers"
related_3_href: "/changelog/"
related_3_label: "Release notes"
---

## How the disk splits data

Beonux keeps system files apart from your personal files and large AI models. Your `/usr` folder stays read-only on EROFS with SHA-256 `dm-verity` checks.

| Volume | Format | Mount | What lives there |
| --- | --- | --- | --- |
| EFI | `vfat` (2 GB) | `/efi` | `systemd-boot` and signed UKIs |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Read-only OS images |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Your files, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman data |
| `@ai_models` | `Btrfs` (`nodatacow`) | `/var/lib/ai-models` | Large GGUF model files |

Because AI models sit in `@ai_models`, OS rollbacks never delete or re-copy multi-GB weights.

## Run an atomic update

`beonux-upgrade` is a small Rust tool that checks hashes and updates your spare slot while you keep working.

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Nothing changes on your live slot until you reboot.

## Roll back a bad boot

On reboot, `beonux-health.service` checks your core services and read-only `/usr` before blessing the new slot. If a new build fails three times, the boot loader picks your last good slot.

You can also roll back by hand any time:

```bash
sudo beonux-upgrade rollback
```

## Refresh the recovery slot

Update the on-disk recovery image with full SHA-256 checks:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
