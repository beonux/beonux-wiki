# Kernel & system tuning

> How beonux-settings delivers CachyOS-grade desktop responsiveness, low-latency audio, and fast local LLM memory mapping out of the box.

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
