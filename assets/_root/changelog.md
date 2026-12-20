# Release notes

> Version history and release milestones for Beonux OS.

## v0.0.1 Preview Release

Initial coordinated release across all 12 `github.com/beonux` repositories:

- **Immutable A/B Core (`beonux-src`, `beonux-upgrade`):** Read-only EROFS + `dm-verity` `/usr`, Btrfs `/home` & `/var` + `@ai_models`, `systemd-sysupdate` atomic swaps, `beonux-health.service` automatic rollback, and zero-dependency Rust `beonux-upgrade` CLI.
- **Live Media & Guided Installer (`beonux-iso`, `beonux-calamares`):** Non-destructive Wayland Live ISO with CachyOS BORE + LTS kernels, Apple Intel T2 MacBook Air 2019 & AMD Zen 4 (`znver4`) auto-detection, Ventoy loopback support, and Dusk-branded Calamares.
- **Desktop & Boot Experience (`beonux-shell`, `beonux-icons`, `beonux-plymouth`, `beonux-settings`):** Niri scrollable-tiling desktop, Dusk & Porcelain themes, Apple-inspired HiDPI `b` Plymouth splash, CachyOS-grade `sysctl`/`udev`/`zram` tuning, and NTS time sync.
- **Apps & Offline Local AI:** AppImage-first `~/Applications`, Distrobox + Podman for Pacman/AUR, `systemd-sysext` overlays, `claude-squad` multi-agent terminal orchestration, SQLite FTS5 `beonux-search`, `Shift+Tab` Zsh suggestions, `Super+Space` `BeonuxAI`, and SHA-256 verified `Qwen2.5-1.5B-Instruct` via `beonux-assist setup`.
- **Security Posture:** Zero listening ports (`ss -tulnp`), default-deny `nftables`, hybrid post-quantum `mlkem768x25519-sha256` SSH, AppArmor, and locked root.

## Versioning policy

Beonux repositories start at `0.0.1` and increment by `0.0.1` (`0.0.999` → `0.1.0`) under `feat/v<next-version>` pull requests verified by automated CI before merging to `main`.
