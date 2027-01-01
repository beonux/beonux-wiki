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
cur_apps: ""
cur_hardware: ""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: " aria-current=\"page\""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Security and SSH | Beonux Wiki"
description: "See what protects a Beonux computer: no open ports, a firewall that refuses by default, post-quantum SSH, signed time and a locked root."
keywords: "nftables, zero ports, post-quantum ssh, mlkem768, ntpd-rs"
translation_key: "security"
headline: "Security and SSH"
lead: "Nobody signs in to your computer from the network. Here is what Beonux closes, and how to check it yourself."
crumb: "Security and SSH"
group_label: "How it works"
toc_1: "Nothing listens to other computers"
toc_1_id: "nothing-listens-to-other-computers"
toc_2: "Post-quantum SSH client keys"
toc_2_id: "post-quantum-ssh-client-keys"
toc_3: "Signed time and name lookups"
toc_3_id: "signed-time-and-name-lookups"
toc_4: "Locked root and kernel guards"
toc_4_id: "locked-root-and-kernel-guards"
prev_href: "/ai-search/"
prev_label: "Local AI and search"
next_href: "/troubleshooting/"
next_label: "Fix common issues"
md_url: "/security.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/security.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/quickstart/"
related_1_label: "First steps"
related_2_href: "/manuals/settings/"
related_2_label: "System Settings"
related_3_href: "/ai-search/"
related_3_label: "Local AI and search"
---

## Nothing listens to other computers

Beonux ships with `sshd` off and a strict `nftables` firewall in `/etc/nftables.conf`. The firewall drops all unknown inbound packets by default.

Verify your live socket list and firewall rules any time:

```bash
ss -tulnp
sudo nft list ruleset
```

On a healthy system, every line names 127.0.0.53 or 127.0.0.54. That part looks up names for your own programs.

## Post-quantum SSH client keys

When you connect out with SSH, Beonux prefers `mlkem768x25519-sha256` first. This hybrid key swap pairs ML-KEM-768 with X25519 to guard sessions against future decryption. Older servers still connect using standard X25519.

Check your active SSH policy with one command:

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

## Signed time and name lookups

Beonux uses `ntpd-rs` with Network Time Security (NTS) to set your clock. NTS proves that the answer comes from the time server. `systemd-resolved` leaves LLMNR and mDNS off.

Your router looks up the addresses of websites. For encrypted lookups (DNS-over-TLS) at Cloudflare, open System Settings, then **Privacy & security**, and turn on **Private lookups**.

While it is on, Beonux may not find devices at home or at work by name. Turn it off to reach the sign-in page of a hotel’s Wi-Fi.

## Locked root and kernel guards

Beonux locks the `root` account at build and install time. Your user account runs admin tasks through `sudo` via the `wheel` group. Kernel sysctl guards also hide kernel pointers, restrict `dmesg`, and block unprivileged eBPF.
