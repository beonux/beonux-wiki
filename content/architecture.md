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
cur_arch: " aria-current=\"page\""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Immutable A/B & Recovery | Beonux Wiki"
description: "Read-only EROFS + dm-verity /usr, atomic A/B slots via systemd-sysupdate, automatic beonux-health rollback, beonux-upgrade CLI, and Btrfs /home & @ai_models."
keywords: "erofs dm-verity, systemd-sysupdate, atomic a/b rollback, beonux-upgrade, btrfs ai_models"
translation_key: "architecture"
headline: "Immutable A/B & recovery"
lead: "How Beonux pairs a cryptographically verified read-only /usr with automatic A/B rollbacks and Btrfs user data snapshots."
crumb: "Immutable A/B & recovery"
group_label: "Architecture & AI"
toc_1: "Storage and partition layout"
toc_1_id: "storage-and-partition-layout"
toc_2: "Atomic updates with beonux-upgrade"
toc_2_id: "atomic-updates-with-beonux-upgrade"
toc_3: "Automatic A/B rollback"
toc_3_id: "automatic-ab-rollback"
toc_4: "Dedicated recovery partition"
toc_4_id: "dedicated-recovery-partition"
prev_href: "/hardware/"
prev_label: "Hardware (Apple T2 & Zen 4)"
next_href: "/ai-search/"
next_label: "Offline AI & system search"
md_url: "/architecture.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/architecture.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/troubleshooting/"
related_1_label: "Troubleshooting & recovery"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/installation/"
related_3_label: "Installation guide"
---

## Storage and partition layout

Beonux separates verified OS binaries from mutable state and large local AI weights:

| Partition / Subvolume | Filesystem | Mount Point | Purpose |
| --- | --- | --- | --- |
| EFI System Partition | `vfat` (2 GiB) | `/efi` | `systemd-boot`, signed Unified Kernel Images (UKIs), and recovery UKI |
| `/usr` Slot A & Slot B | `EROFS` + `dm-verity` (SHA-256) | `/usr` | Read-only cryptographically verified OS image swapped atomically |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | User files, `~/Applications`, and Distrobox environments |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Mutable system state, Podman storage, and logs |
| `@ai_models` | `Btrfs` (`nodatacow,noatime`) | `/var/lib/ai-models` | Multi-GB GGUF weights kept isolated from OS rollbacks |

<div class="callout callout-note" role="note">
<p><strong class="callout-h">dm-verity algorithm</strong> Per the systemd Discoverable Partitions Specification (<code>repart.d</code>), Beonux uses SHA-256 Merkle trees for <code>dm-verity</code> block verification of <code>/usr</code>.</p>
</div>

## Atomic updates with `beonux-upgrade`

`beonux-upgrade` is a zero-dependency Rust utility (`#![forbid(unsafe_code)]`) managing A/B slot updates, SHA-256 manifest verification, and recovery partition refreshes:

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Updates download into the inactive slot in the background without disturbing your running desktop. On reboot, `systemd-boot` boots the new UKI with automatic boot-counting (`+3-0`).

## Automatic A/B rollback

After booting into a new slot, `beonux-health.service` runs before `systemd-bless-boot.service`:

- Verifies read-only `/usr` mount & `dm-verity` status.
- Verifies critical services (`nftables`, `greetd`, `systemd-networkd`, `systemd-resolved`).
- Only marks the slot as good once all health checks pass. If a new update fails to boot 3 times, `systemd-boot` automatically falls back to the previous known-good slot.

You can also trigger a manual rollback at any time:

```bash
sudo beonux-upgrade rollback
```

## Dedicated recovery partition

Refresh or verify the on-disk recovery environment atomically with:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```

`beonux-upgrade` verifies the SHA-256 digest of the new recovery image before atomically replacing the active recovery entry and updating `beonux-recovery.conf`.
