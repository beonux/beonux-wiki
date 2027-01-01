# What Beonux tunes for you

> Nothing here needs your attention. If you like to know what is set, and where, this page lists it. We have published no speed test yet.

## One build for your processor

There is one Beonux image. It suits processors with the `x86-64-v3` instructions: Intel Core from 2013 on, and AMD Ryzen. We have not tried the MacBook Air 2019 yet.

It runs the CachyOS BORE kernel. Its scheduler is made to favour the app you are using when all cores are busy.

## Kernel rules

Beonux adds one file of kernel rules, `/usr/lib/sysctl.d/99-beonux-hardening.conf`. It hides kernel addresses, and only an administrator can look into a running app.

It also sets `vm.max_map_count = 2147483642` for apps that map many files, such as local AI models.

## Memory and swap

When memory runs short, Beonux packs idle data with `zstd` and keeps it in memory (zram). This space is as large as your memory, up to 16 GB. Beonux sets Hugepages to `madvise`, so an app gets them when it asks.

## Wayland and the terminal

Beonux sets native Wayland flags for Firefox, Qt, SDL and Electron apps. The terminal comes with `eza`, `bat`, `rg`, `fd` and `starship`.
