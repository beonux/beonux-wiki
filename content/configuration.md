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
cur_config: " aria-current=\"page\""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Kernel & System Tuning | Beonux Wiki"
description: "CachyOS BORE kernel, x86-64-v3 and znver4 CPU tiers, sysctl performance and hardening, udev NVMe/SSD/HDD I/O schedulers, zram, and Wayland environment."
keywords: "cachyos bore kernel, sysctl tuning, udev io scheduler, zram zstd, transparent hugepages"
translation_key: "config"
headline: "Kernel & system tuning"
lead: "How beonux-settings delivers CachyOS-grade desktop responsiveness, low-latency audio, and fast local LLM memory mapping out of the box."
crumb: "Kernel & system tuning"
group_label: "Desktop & hardware"
toc_1: "CPU microarchitecture tiers"
toc_1_id: "cpu-microarchitecture-tiers"
toc_2: "Sysctl performance and hardening"
toc_2_id: "sysctl-performance-and-hardening"
toc_3: "Storage I/O schedulers and zram"
toc_3_id: "storage-io-schedulers-and-zram"
toc_4: "Wayland, audio, and shell defaults"
toc_4_id: "wayland-audio-and-shell-defaults"
prev_href: "/quickstart/"
prev_label: "First steps & shortcuts"
next_href: "/apps/"
next_label: "Apps, AppImage & Distrobox"
md_url: "/configuration.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/configuration.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/installation/"
related_1_label: "Installation guide"
related_2_href: "/hardware/"
related_2_label: "Hardware (Apple T2 & Zen 4)"
related_3_href: "/changelog/"
related_3_label: "Release notes"
---

## CPU microarchitecture tiers

Beonux intentionally ships **one desktop** (`Niri` + `beonux-shell`) across **two CPU tiers** to maximize compiler optimizations without mirror bloat:

| Tier | Target Hardware | Key ISA Features |
| --- | --- | --- |
| `x86-64-v3` | Universal modern Intel & AMD, including Apple Intel MacBook Air 2019 | AVX2, BMI2, FMA, F16C |
| `znver4` | AMD Ryzen 7000/8000/9000 & Geekom A9 | AVX-512, Zen 4 pipeline scheduling |

Both tiers ship with the **CachyOS BORE** kernel (`linux-cachyos`) for smooth interactive latency even while CPU cores are saturated by Rust builds or local LLM token generation, plus `linux-cachyos-lts` as a fallback on Live media.

## Sysctl performance and hardening

`beonux-settings` separates performance and hardening into two non-overlapping drop-ins under `/usr/lib/sysctl.d/`:

- `70-beonux-performance.conf`: enables `net.core.default_qdisc = cake`, `net.ipv4.tcp_congestion_control = bbr`, `net.ipv4.tcp_fastopen = 3`, `vm.vfs_cache_pressure = 50`, bounded dirty writeback (`256 MiB` / `64 MiB`), `kernel.nmi_watchdog = 0`, and high `fs.inotify.max_user_watches = 524288`.
- `99-beonux-hardening.conf`: enforces `kernel.kptr_restrict = 2`, `kernel.dmesg_restrict = 1`, `kernel.yama.ptrace_scope = 2`, `vm.max_map_count = 2147483642` (for gaming and `mmap` LLM weights), `vm.swappiness = 150`, and `vm.page-cluster = 0`.

## Storage I/O schedulers and zram

- **udev I/O schedulers** (`60-beonux-ioschedulers.rules`): automatically assigns `none` to NVMe namespaces, `mq-deadline` to non-rotational SATA/VirtIO SSDs, and `bfq` to spinning disks.
- **Compressed zram swap** (`zram-generator.conf`): creates a `zstd`-compressed swap device up to `min(ram, 16384)` MiB at priority 100.
- **Transparent Hugepages** (`20-beonux-thp.conf`): configures `madvise` with `defer+madvise` defragmentation so `llama.cpp` and compilers benefit from hugepages without desktop compaction stalls.
- **Journal & coredump caps**: limits persistent systemd journals to `100M` and coredumps to `512M` total.

## Wayland, audio, and shell defaults

- `10-beonux-wayland.conf` exports `MOZ_ENABLE_WAYLAND=1`, `QT_QPA_PLATFORM=wayland;xcb`, `SDL_VIDEODRIVER=wayland,x11`, and `ELECTRON_OZONE_PLATFORM_HINT=auto`.
- `20-beonux-audio.conf` and `50-beonux-audio-latency.rules` grant `@audio` and `@wheel` realtime priority (`rtprio 95`) and `memlock unlimited` for glitch-free PipeWire audio.
- `90-beonux-rust-userland.sh` sets `EDITOR=hx` and wires `eza`, `bat`, `ripgrep`, `fd`, `dust`, `duf`, `procs`, `zoxide`, and `starship` in interactive shells.
