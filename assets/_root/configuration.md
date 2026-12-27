# Speed and tuning

> Beonux ships pre-tuned for fast frames, low sound lag, and smooth local AI on day one.

## Two focused CPU tiers

Beonux builds one desktop for two CPU targets. This keeps builds small while giving your chip full speed.

| Tier | Best for | Key chip support |
| --- | --- | --- |
| `x86-64-v3` | Most Intel and AMD PCs. The MacBook Air 2019 is not tested yet | AVX2, FMA, BMI2 |
| `znver4` | AMD Ryzen 7000/8000/9000 and Geekom A9 | AVX-512, Zen 4 tuning |

Both builds run the CachyOS BORE kernel. Your mouse and windows stay smooth even when all CPU cores run heavy jobs.

## Kernel and network speed

Beonux splits kernel rules into two clean files under `/usr/lib/sysctl.d/`. They never clash.

The speed file turns on `cake` queueing and `bbr` for steady web speed. It also raises file watch caps for large code repos and keeps disk writes smooth. The hardening file sets `vm.max_map_count = 2147483642` for games and local AI models.

## Disk rules and zram swap

Beonux picks the best disk queue for each drive on boot via udev rules:

- NVMe drives use `none` for direct speed.
- SATA and VirtIO SSDs use `mq-deadline`.
- Hard drives use `bfq` so your desktop stays snappy.

Beonux also turns on `zstd` compressed zram swap up to 16 GB. It sets Hugepages to `madvise` so `llama.cpp` loads fast without hitching your desktop. Log files cap at 100 MB so they never fill your drive.

## Wayland and clean audio

Beonux sets native Wayland flags for Firefox, Qt, SDL, and Electron apps. Audio rules grant PipeWire real-time rights so sound stays crisp under load. Interactive shells load `eza`, `bat`, `rg`, `fd`, and `starship` by default.
