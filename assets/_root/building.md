# Build from source

> Every part of Beonux lives in open GitHub repos. Build the system image on your own machine.

## Explore the repos

We split Beonux into clear, small repos under `github.com/beonux` so anyone can read, test, and send fixes fast.

| Repo | What it builds |
| --- | --- |
| `beonux-core` | `mkosi` EROFS + `dm-verity` OS images |
| `beonux-settings` | System Settings, one app for every setting |
| `beonux-ai` | The offline assistant, off until you turn it on |
| `beonux-plymouth` | Dusk and Porcelain centred `b` boot splash |
| `beonux-upgrade` | Rust A/B update and recovery tool |
| `beonux-recovery` | EFI recovery tools for boot slots and snapshots |
| `beonux-decisions` | Rules for updates and for erasing a disk, with proofs |
| `beonux-shell` | Beonux Shell |
| `beonux-makiniri` | The scrolling window manager |
| `beonux-icons` | Plain `b` logo and Dusk/Porcelain icons |
| `beonux-fonts` | Beonux Sans and the language fonts |
| `beonux.github.io` | Main site (`beonux.com`) |
| `beonux-wiki` | This handbook (`docs.beonux.com`) |
| `beonux-press` | Press kit |
| `.github` | Org profile and standards |

## Build the OS disk image

Use a disposable Linux machine with the tools that the [README](https://github.com/beonux/beonux-core#requirements) lists. The last line starts the new image in a virtual computer and tests it:

```bash
git clone https://github.com/beonux/beonux-core.git
cd beonux-core
make test
make build PROFILE=x86-64-v3
make test-vm PROFILE=x86-64-v3
```

## Run automated tests

Most Beonux repos have `make check`. It runs their checks and leaves your system as it is.
