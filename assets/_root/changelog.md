# Release notes

> See what ships in our first Beonux OS 0.0.1 release across all 15 repos.

## What ships in 0.0.1

Beonux OS 0.0.1 launches all 15 repos in lockstep:

- **Safe A/B core:** Read-only EROFS + `dm-verity` `/usr`, Btrfs `/home` and `@ai_models`, and the Rust `beonux-upgrade` tool.
- **Live ISO and installer:** Wayland Live ISO with BORE and LTS kernels, Apple T2 and Zen 4 support, and Dusk Calamares.
- **Calm desktop:** Niri, Beonux Shell in Dusk and Porcelain, HiDPI `b` Plymouth splash, and pre-tuned sysctl, udev, and zram.
- **Apps and local AI:** AppImages in `~/Applications`, Distrobox for AUR, Claude Squad, FTS5 search, `Shift + Tab` hints, and `Qwen2.5-1.5B`.
- **Strong defaults:** Zero open ports, default-deny `nftables`, post-quantum SSH keys, NTS time sync, and locked root.

## How we version releases

Every Beonux repo starts at `0.0.1` and steps up by `0.0.1` (`0.0.999` moves to `0.1.0`). Each change goes through a `feat/v<next>` pull request with green checks before merge.
