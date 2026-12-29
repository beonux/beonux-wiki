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
cur_arch: " aria-current=\"page\""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Updates | Beonux Wiki"
description: "See how Beonux splits your disk, keeps the system read-only, tries an update beside the old version and goes back when it fails."
keywords: "erofs, dm-verity, a/b updates, beonux-upgrade, rollback, btrfs"
translation_key: "architecture"
headline: "Update. Change your mind. Go back."
lead: "Beonux keeps two copies of the system. An update goes into the spare one, so the version you know is still there."
crumb: "Updates"
group_label: "How it works"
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
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/architecture.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/apps/"
related_1_label: "Apps and containers"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/troubleshooting/"
related_3_label: "Fix common issues"
---

## How the disk splits data

Beonux keeps system files apart from your personal files and large AI models. Your `/usr` folder stays read-only on EROFS with SHA-256 `dm-verity` checks.

| Volume | Format | Mount | What lives there |
| --- | --- | --- | --- |
| EFI | `vfat` (1 GB) | `/efi` | `systemd-boot` and the signed startup files |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Read-only OS images |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Your files, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman data |
| `@ai_models` | `Btrfs` (no copy-on-write) | `/var/lib/ai-models` | Large GGUF model files |

Because AI models sit in `@ai_models`, OS rollbacks never delete or re-copy multi-GB weights.

## Run an atomic update

No version is out yet, so there is nothing to update to today. Later, open **System Settings**, **General**, then **Updates**. Choose **Look now**, then **Install**, and restart to try the new version.

In a terminal, `beonux-update --try-once` does the same.

For specialists, there is `beonux-upgrade`. It checks each file and fills the spare copy while you work.

```bash
beonux-upgrade status
beonux-upgrade check
sudo beonux-upgrade update
```

Nothing changes in the version you are using until you restart.

## Roll back a bad boot

After a restart, Beonux checks that the new version works before it keeps it. If the screen hangs, turn the PC off and on yourself.

A version from `beonux-upgrade update` gets three starts. If all three fail, Beonux starts the old one.

A version from `beonux-update --try-once` gets one start only. The next restart brings the old version back. To keep the new one, run `beonux-update --keep`.

You can also roll back by hand any time:

```bash
sudo beonux-upgrade rollback
```

## Refresh the recovery slot

Update the on-disk recovery image with full SHA-256 checks:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
