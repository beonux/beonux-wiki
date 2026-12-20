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
cur_install: " aria-current=\"page\""
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Installation Guide | Beonux Wiki"
description: "Hardware requirements, SHA-256 ISO verification, USB flashing (Rufus, Etcher, Ventoy, dd), Live boot, and Beonux Calamares or CLI installation."
keywords: "install beonux os, live iso usb, ventoy, rufus, calamares, beonux-install"
translation_key: "install"
headline: "Installation guide"
lead: "Boot Beonux OS live without touching your internal drive, verify the ISO checksum, and install on bare metal with Calamares or the atomic image CLI."
crumb: "Installation guide"
group_label: "Get started"
toc_1: "Hardware requirements"
toc_1_id: "hardware-requirements"
toc_2: "Verify the Live ISO"
toc_2_id: "verify-the-live-iso"
toc_3: "Create a bootable USB drive"
toc_3_id: "create-a-bootable-usb-drive"
toc_4: "Boot the live Wayland session"
toc_4_id: "boot-the-live-wayland-session"
toc_5: "Install with Beonux Calamares or CLI"
toc_5_id: "install-with-beonux-calamares-or-cli"
prev_href: "/"
prev_label: "Home"
next_href: "/quickstart/"
next_label: "First steps & shortcuts"
md_url: "/installation.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/installation.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/hardware/"
related_1_label: "Hardware (Apple T2 & Zen 4)"
related_2_href: "/changelog/"
related_2_label: "Release notes"
related_3_href: "/troubleshooting/"
related_3_label: "Troubleshooting & recovery"
---

## Hardware requirements

Bare-metal installation is strongly recommended over virtual machines for GPU acceleration, audio latency, and hardware security testing.

| Resource | Minimum | Recommended |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (AVX2, e.g. Intel Haswell+ / Apple MacBook Air 2019) | AMD Ryzen Zen 4/5 (`znver4`) or modern Intel Core |
| Memory (RAM) | 3 GB | 8 GB or more (16 GB+ for local 7B LLMs) |
| Storage | 30 GB | 50 GB+ NVMe / SSD |
| USB media | 8 GB+ USB 3.0 flash drive | 16 GB+ USB 3.0 flash drive |
| Firmware | UEFI 64-bit | UEFI with TPM 2.0 |
| Network | Stable internet for online Calamares install | Wired Ethernet or Wi-Fi (`iwd`) |

## Verify the Live ISO

Always verify the SHA-256 digest before flashing your USB drive.

```bash
shasum -a 256 -c beonux-live-0.0.1-x86_64.iso.sha256
# Or use the built-in helper from beonux-iso:
./scripts/verify-iso.sh beonux-live-0.0.1-x86_64.iso
```

## Create a bootable USB drive

Use any standard raw/ISO image writer:

- **Linux (`dd` or `flash-usb.sh`):**

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh beonux-live-0.0.1-x86_64.iso /dev/sdX
```

- **Windows:** Use **Rufus** in **ISO image mode** (or DD mode) or **balenaEtcher**.
- **macOS:** Use **balenaEtcher** or `diskutil unmountDisk` followed by `dd`.
- **Multi-boot USB:** Drop the ISO directly onto a **Ventoy** drive (`archiso/grub/loopback.cfg` is included out of the box).

## Boot the live Wayland session

Disable Secure Boot temporarily if you have not enrolled Beonux signing keys, then select the USB drive from your UEFI boot menu (hold **Option / Alt** at startup on Intel Macs).

The Live ISO provides four systemd-boot entries:

1. **Beonux OS Live (CachyOS BORE kernel)** — default for modern AMD and Intel hardware.
2. **Beonux OS Live (Apple Intel T2 / MacBook Air 2019)** — passes T2-safe PCI/EFI flags and loads `apple-bce`.
3. **Beonux OS Live (LTS kernel)** — broad compatibility fallback.
4. **Beonux OS Live (Safe graphics / nomodeset)** — diagnostic fallback for problematic GPUs.

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Non-destructive live boot</strong> The Live ISO masks <code>systemd-gpt-auto-generator</code> and stores journal logs in RAM, guaranteeing that booting the live environment never auto-mounts or modifies files on your internal hard drive.</p>
</div>

## Install with Beonux Calamares or CLI

Once on the live Niri + Beonux Shell desktop:

- **Graphical Installer (`beonux-calamares`):** Launch **Install Beonux OS** from the Super+Space launcher. Calamares automatically detects `znver4` vs `x86-64-v3` and Apple T2 hardware, formats Btrfs with `zstd:1` compression and a dedicated `@ai_models` (`/var/lib/ai-models`) subvolume, optionally configures LUKS2 encryption, and installs Niri + Beonux Shell.
- **Immutable Image CLI (`beonux-install`):** To write a pre-built verified EROFS + `dm-verity` A/B disk image directly:

```bash
beonux-install --detect
sudo beonux-install --disk /dev/nvme0n1
```

Continue to [First steps & shortcuts](/quickstart/) after rebooting into your new system.
