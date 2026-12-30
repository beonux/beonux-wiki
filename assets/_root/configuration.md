# What Beonux tunes for you

> Nothing here needs your attention. If you like to know what is set, and where, this page lists it. We have published no speed test yet.

## Two focused CPU tiers

Beonux builds one desktop for two CPU targets. Each build uses what its family of chips can do.

| Tier | Best for | Key chip support |
| --- | --- | --- |
| `x86-64-v3` | Most Intel and AMD PCs. The MacBook Air 2019 is not tested yet | AVX2, FMA, BMI2 |
| `znver4` | AMD Ryzen 7000/8000/9000 | AVX-512, Zen 4 tuning |

Both builds run the CachyOS BORE kernel. Its scheduler is made to favour the app you are using when all cores are busy.

## Kernel rules

Beonux adds one file of kernel rules, `/usr/lib/sysctl.d/99-beonux-hardening.conf`. It hides kernel addresses, and only an administrator can look into a running app.

It also sets `vm.max_map_count = 2147483642` for apps that map many files, such as local AI models.

## Memory and swap

When memory runs short, Beonux packs idle data with `zstd` and keeps it in memory (zram). This space is as large as your memory, up to 16 GB. Beonux sets Hugepages to `madvise`, so an app gets them when it asks.

## Wayland and the terminal

Beonux sets native Wayland flags for Firefox, Qt, SDL and Electron apps. The terminal comes with `eza`, `bat`, `rg`, `fd` and `starship`.
