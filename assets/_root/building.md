# Build from source

> Every part of Beonux lives in open GitHub repos. Build disk images or Live ISOs on your own machine.

## Explore the repos

We split Beonux into clear, small repos under `github.com/beonux` so anyone can read, test, and send fixes fast.

| Repo | What it builds |
| --- | --- |
| `beonux-core` | `mkosi` EROFS + `dm-verity` OS images |
| `beonux-iso` | Live USB ISO builder (`buildiso.sh`) |
| `beonux-calamares` | Guided desktop installer configs and Dusk theme |
| `beonux-settings` | Kernel tuning, window defaults, and System Settings |
| `beonux-ai` | The offline assistant, off until you turn it on |
| `beonux-plymouth` | Dusk and Porcelain centered `b` boot splash |
| `beonux-upgrade` | Rust A/B update and recovery tool |
| `beonux-recovery` | EFI recovery tools for boot slots and snapshots |
| `beonux-decisions` | Rules for updates and rollback, with proofs |
| `beonux-shell` | Beonux Shell |
| `beonux-makiniri` | The scrolling window manager |
| `beonux-icons` | Plain `b` logo and Dusk/Porcelain icons |
| `beonux-fonts` | Beonux Sans and the language fonts |
| `beonux.github.io` | Main site (`beonux.com`) |
| `beonux-wiki` | This handbook (`wiki.beonux.com`) |
| `beonux-press` | Press kit and launch guide |
| `.github` | Org profile and standards |

## Build the OS disk image

Clone `beonux-core`, pull the shell and icon assets, run the checks, and build with `mkosi`:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-core.git
cd beonux-core
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Build the Live ISO

Install `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools`, and `grub` on an Arch or CachyOS host, then run:

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Run automated tests

Every Beonux repo supports `make test`. It checks syntax, runs unit tests, and stages installs into a temp folder without touching your host.
