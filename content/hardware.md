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
cur_hardware: " aria-current=\"page\""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Hardware Compatibility (Apple T2 & AMD Zen 4) | Beonux Wiki"
description: "Tested hardware guidance for Apple Intel MacBook Air 2019 (T2), AMD Ryzen Zen 4 (Geekom A9), HiDPI Retina displays, Wi-Fi (iwd), and Bluetooth."
keywords: "apple t2 linux, macbook air 2019 linux, amd zen 4 linux, geekom a9 linux, hidpi niri"
translation_key: "hardware"
headline: "Hardware compatibility"
lead: "First-class support for both Apple Intel T2 laptops (such as the 2019 MacBook Air) and modern AMD Ryzen Zen 4 desktops (such as the Geekom A9)."
crumb: "Hardware (Apple T2 & Zen 4)"
group_label: "Desktop & hardware"
toc_1: "Apple Intel T2 (MacBook Air 2019)"
toc_1_id: "apple-intel-t2-macbook-air-2019"
toc_2: "AMD Ryzen Zen 4 (Geekom A9)"
toc_2_id: "amd-ryzen-zen-4-geekom-a9"
toc_3: "Displays and HiDPI scaling"
toc_3_id: "displays-and-hidpi-scaling"
toc_4: "Wi-Fi (iwd) and Bluetooth"
toc_4_id: "wi-fi-iwd-and-bluetooth"
prev_href: "/apps/"
prev_label: "Apps, AppImage & Distrobox"
next_href: "/architecture/"
next_label: "Immutable A/B & recovery"
md_url: "/hardware.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/hardware.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/installation/"
related_1_label: "Installation guide"
related_2_href: "/configuration/"
related_2_label: "Kernel & system tuning"
related_3_href: "/troubleshooting/"
related_3_label: "Troubleshooting & recovery"
---

## Apple Intel T2 (MacBook Air 2019)

Beonux OS explicitly supports `x86-64-v3` Apple Intel T2 hardware (`MacBookAir8,2`, `MacBookPro15,*`, `MacBookPro16,*`):

1. Before booting the Live USB, open macOS **Startup Security Utility** (hold `Cmd + R` at boot), set **Secure Boot** to **No Security**, and enable **Allow booting from external or removable media**.
2. Hold **Option / Alt** on startup and select **EFI Boot**.
3. Pick **Beonux OS Live (Apple Intel T2)** (`02-beonux-t2.conf`) from the boot menu.
4. Both `beonux-calamares` (`beonux-calamares-hwdetect.sh`) and `beonux-install --detect` automatically identify Apple T2 DMI IDs, select the `x86-64-v3` package tier, and write `/etc/modules-load.d/beonux-apple-t2.conf` (`apple-bce`, `hid-apple`).

## AMD Ryzen Zen 4 (Geekom A9)

AMD Ryzen 7000/8000/9000 systems (including mini-PCs like the **Geekom A9**) are detected automatically via `AuthenticAMD` + `avx512f` + `avx512vl` CPU flags:

- Selects the `znver4` optimized image and package tier.
- Uses open-source `amdgpu` + Mesa RADV Vulkan drivers out of the box.
- Pairs cleanly with unified system RAM for local `llama.cpp` inference.

## Displays and HiDPI scaling

- `beonux-plymouth` automatically switches to `logo@2x.png` on panels at or above `2200×1350` (including the 2560×1600 Retina display on the 2019 MacBook Air and 4K monitors).
- Niri supports per-output fractional scaling directly in `~/.config/niri/config.kdl`.

## Wi-Fi (`iwd`) and Bluetooth

Beonux uses `systemd-networkd`, `systemd-resolved` (DNS-over-TLS), and `iwd` for fast, low-overhead wireless connectivity:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```

You can also connect graphically through the **Beonux Shell Control Centre** (`Super + A`).
