# Building from source

> Every component of Beonux OS is open source across 12 modular repositories under github.com/beonux.

## Repository map

| Repository | Responsibility |
| --- | --- |
| `beonux/beonux-src` | `mkosi` immutable EROFS + `dm-verity` image builder (`x86-64-v3`, `znver4`) |
| `beonux/beonux-iso` | Archiso Live ISO builder (`sudo ./buildiso.sh -p desktop -v -w`) & `beonux-install` |
| `beonux/beonux-calamares` | Guided Calamares installer configs, Dusk branding, and CPU/T2 detection |
| `beonux/beonux-settings` | System tuning (`sysctl`, `udev`, `zram`, `ntpd-rs`), Niri/Shell defaults, AI tools |
| `beonux/beonux-plymouth` | Apple-inspired Dusk & Porcelain Plymouth boot themes |
| `beonux/beonux-upgrade` | Zero-dependency Rust A/B update, health-check, and recovery CLI |
| `beonux/beonux-shell` | Dusk & Porcelain desktop shell + `BeonuxAI` Spotlight plugin |
| `beonux/beonux-icons` | Canonical plain `b` mark and Dusk/Porcelain icon themes |
| `beonux/beonux.github.io` | Marketing site (`beonux.com`) |
| `beonux/beonux-wiki` | This handbook (`wiki.beonux.com`) |
| `beonux/beonux-press` | Press kit, reviewer's guide, and launch artefacts |
| `beonux/.github` | Organization profile and shared standards |

## Building the immutable OS image

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-src.git
cd beonux-src
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Building the Live ISO

Install `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools`, and `grub` on an Arch/CachyOS host, then run:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Running repository test suites

Every Beonux repository exposes a standard `make test` target that runs syntax checks, structural validators, unit tests, and staged `DESTDIR` install verification without touching your host system.
