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
cur_arch: ""
cur_ai: ""
cur_security: " aria-current=\"page\""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Security & PQC SSH | Beonux Wiki"
description: "Zero listening network ports, default-deny nftables firewall, hybrid post-quantum ML-KEM768 + X25519 SSH, NTS encrypted time sync, AppArmor, and locked root."
keywords: "zero listening ports, nftables default deny, post-quantum ssh mlkem768, ntpd-rs nts, apparmor"
translation_key: "security"
headline: "Security & PQC SSH"
lead: "Defense in depth by default: zero listening ports, default-deny nftables, hybrid post-quantum SSH key agreement, and encrypted Network Time Security."
crumb: "Security & PQC SSH"
group_label: "Architecture & AI"
toc_1: "Zero listening ports & nftables"
toc_1_id: "zero-listening-ports-nftables"
toc_2: "Post-quantum SSH key agreement"
toc_2_id: "post-quantum-ssh-key-agreement"
toc_3: "Encrypted time sync (NTS) & AppArmor"
toc_3_id: "encrypted-time-sync-nts-apparmor"
toc_4: "Kernel hardening & locked root"
toc_4_id: "kernel-hardening-locked-root"
prev_href: "/ai-search/"
prev_label: "Offline AI & system search"
next_href: "/troubleshooting/"
next_label: "Troubleshooting & recovery"
md_url: "/security.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/security.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/changelog/"
related_1_label: "Release notes"
related_2_href: "/configuration/"
related_2_label: "Kernel & system tuning"
related_3_href: "/ai-search/"
related_3_label: "Offline AI & system search"
---

## Zero listening ports & nftables

Beonux ships with `sshd.service` disabled and a strict default-deny inbound firewall at `/etc/nftables.conf`:

- **Input chain policy:** `drop` (allows only `lo`, `established,related`, required ICMPv6 neighbor discovery, and DHCPv6 client responses).
- **Forward chain policy:** `drop`.
- **Verification:** Run `ss -tulnp` on a fresh boot to verify zero exposed network listeners. (When you enable the optional local AI daemon, `llama-server` binds strictly to loopback `127.0.0.1:11434`.)

```bash
ss -tulnp
sudo nft list ruleset
```

## Post-quantum SSH key agreement

`/etc/ssh/ssh_config.d/10-beonux-pqc.conf` configures the OpenSSH client to prefer NIST FIPS 203 hybrid post-quantum key exchange before classical fallbacks:

```text
Host *
    KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,curve25519-sha256,curve25519-sha256@libssh.org
```

Verify effective client configuration with:

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

<div class="callout callout-note" role="note">
<p><strong class="callout-h">Scope</strong> This policy applies to outbound OpenSSH key exchange. Older servers gracefully negotiate the classical X25519 fallback.</p>
</div>

## Encrypted time sync (NTS) & AppArmor

- **Network Time Security (`ntpd-rs`):** `/etc/ntpd-rs/ntp.toml` authenticates clock synchronization via NTS against `time.cloudflare.com`, `nts.netnod.se`, and `ptbtime1.ptb.de`, replacing unauthenticated NTP.
- **DNS-over-TLS (`systemd-resolved`):** `/etc/systemd/resolved.conf.d/10-beonux-dot.conf` enables opportunistic DNS-over-TLS and disables LLMNR/mDNS spoofing vectors.
- **AppArmor:** Enabled at boot via `10-beonux.preset`.

## Kernel hardening & locked root

- The `root` account is locked at build and install time; administrative tasks use your user account in the `wheel` group via `sudo` (`/etc/sudoers.d/10-wheel`, mode `0440`).
- `/usr/lib/sysctl.d/99-beonux-hardening.conf` restricts kernel pointers, `dmesg`, unprivileged eBPF, `kexec_load`, `ptrace`, and hardlink/symlink attacks.
