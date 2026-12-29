# Release notes

> See what the first release, Beonux OS 0.0.1, will hold. It is not out yet.

## What ships in 0.0.1

Beonux OS 0.0.1 is not out yet. This is what it will hold:

- **Safe A/B core:** Read-only EROFS + `dm-verity` `/usr`, Btrfs `/home` and `@ai_models`, and the Rust `beonux-upgrade` tool.
- **Live ISO and installer:** Wayland Live ISO with BORE and LTS kernels, a start entry for Apple T2 Macs (not tested yet), a Zen 4 build, and a guided installer.
- **The desktop:** Our own scrolling window manager, Beonux Shell in Dusk and Porcelain, HiDPI `b` Plymouth splash, and our own sysctl, udev and zram settings.
- **Apps and local AI:** AppImages in `~/Applications`, Distrobox for AUR, FTS5 search, `Shift + Tab` hints, and `Qwen2.5-1.5B`.
- **Strong defaults:** Zero open ports, default-deny `nftables`, post-quantum SSH keys, NTS time sync, and locked root.

## How we version releases

Every Beonux repo starts at `0.0.1` and steps up by `0.0.1` (`0.0.999` moves to `0.1.0`). Each change goes through a `feat/v<next>` pull request with green checks before merge.
