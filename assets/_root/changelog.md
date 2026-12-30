# Release notes

> See what the first release, Beonux OS 0.0.1, will hold. It is not out yet.

## What ships in 0.0.1

Beonux OS 0.0.1 is not out yet. This is what it will hold:

- **Safe A/B core:** Read-only EROFS + `dm-verity` `/usr`, a Btrfs volume for your files, and the Rust `beonux-upgrade` tool.
- **One image to try and to install:** Start it from a USB key, look around, then install the same system. It has a second build for Zen 4, and the drivers for Macs with a T2 chip (not tested yet).
- **The desktop:** Our own scrolling window manager, Beonux Shell in Dusk and Porcelain, HiDPI `b` Plymouth splash, and our own sysctl, udev and zram settings.
- **Apps and local AI:** AppImages in `~/Applications`, Distrobox for AUR, FTS5 search, `Shift + Tab` hints, and `Qwen2.5-1.5B`.
- **Strong defaults:** Zero open ports, default-deny `nftables`, post-quantum SSH keys, NTS time sync, and locked root.

## How we version releases

Every Beonux repo starts at `0.0.1` and steps up by `0.0.1` (`0.0.999` moves to `0.1.0`). Each change goes through a `feat/v<next>` pull request with green checks before merge.
