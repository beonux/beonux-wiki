# What Beonux tunes for you

> Nothing here needs your attention. If you like to know what is set, and where, this page lists it. We have published no speed test yet.

## Two focused CPU tiers

Beonux builds one desktop for two CPU targets. Each build uses what its family of chips can do.

| Tier | Best for | Key chip support |
| --- | --- | --- |
| `x86-64-v3` | Most Intel and AMD PCs. The MacBook Air 2019 is not tested yet | AVX2, FMA, BMI2 |
| `znver4` | AMD Ryzen 7000/8000/9000 | AVX-512, Zen 4 tuning |

Both builds run the CachyOS BORE kernel. Its scheduler is made to favour the app you are using when all cores are busy.

## Kernel and network speed

Beonux splits kernel rules into two clean files under `/usr/lib/sysctl.d/`.

The speed file turns on `cake` queueing and `bbr` for steady web speed. It also raises file watch caps for large code repos and keeps disk writes smooth. The hardening file sets `vm.max_map_count = 2147483642` for apps that map many files, such as local AI models.

## Disk rules and zram swap

Beonux picks the best disk queue for each drive on boot via udev rules:

- NVMe drives use `none`.
- SATA and VirtIO SSDs use `mq-deadline`.
- Hard drives use `bfq`.

Beonux also turns on `zstd` compressed zram swap up to 16 GB. It sets Hugepages to `madvise`. Log files cap at 100 MB so they never fill your drive.

## Wayland and clean audio

Beonux sets native Wayland flags for Firefox, Qt, SDL, and Electron apps. Audio rules grant PipeWire real-time rights so sound stays crisp under load. Interactive shells load `eza`, `bat`, `rg`, `fd`, and `starship` by default.
