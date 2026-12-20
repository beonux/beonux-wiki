# Installation guide

> Boot Beonux OS live without touching your internal drive, verify the ISO checksum, and install on bare metal with Calamares or the atomic image CLI.

## Hardware requirements

Bare-metal installation is strongly recommended over virtual machines for GPU acceleration, audio latency, and hardware security testing.

| Resource | Minimum | Recommended |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (AVX2, e.g. Intel Haswell+ / Apple MacBook Air 2019) | AMD Ryzen Zen 4/5 (`znver4`) or modern Intel Core |
| Memory (RAM) | 3 GB | 8 GB or more (16 GB+ for local 7B LLMs) |
| Storage | 30 GB | 50 GB+ NVMe / SSD |
| USB media | 8 GB+ USB 3.0 flash drive | 16 GB+ USB 3.0 flash drive |
| Firmware | UEFI 64-bit | UEFI with TPM 2.0 |
| Network | Stable internet for online Calamares install | Wired Ethernet or Wi-Fi (`iwd`) |

## Verify the Live ISO

Always verify the SHA-256 digest before flashing your USB drive.

```bash
shasum -a 256 -c beonux-live-0.0.1-x86_64.iso.sha256
# Or use the built-in helper from beonux-iso:
./scripts/verify-iso.sh beonux-live-0.0.1-x86_64.iso
```

## Create a bootable USB drive

Use any standard raw/ISO image writer:

- **Linux (`dd` or `flash-usb.sh`):**

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh beonux-live-0.0.1-x86_64.iso /dev/sdX
```

- **Windows:** Use **Rufus** in **ISO image mode** (or DD mode) or **balenaEtcher**.
- **macOS:** Use **balenaEtcher** or `diskutil unmountDisk` followed by `dd`.
- **Multi-boot USB:** Drop the ISO directly onto a **Ventoy** drive (`archiso/grub/loopback.cfg` is included out of the box).

## Boot the live Wayland session

Disable Secure Boot temporarily if you have not enrolled Beonux signing keys, then select the USB drive from your UEFI boot menu (hold **Option / Alt** at startup on Intel Macs).

The Live ISO provides four systemd-boot entries:

1. **Beonux OS Live (CachyOS BORE kernel)** — default for modern AMD and Intel hardware.
2. **Beonux OS Live (Apple Intel T2 / MacBook Air 2019)** — passes T2-safe PCI/EFI flags and loads `apple-bce`.
3. **Beonux OS Live (LTS kernel)** — broad compatibility fallback.
4. **Beonux OS Live (Safe graphics / nomodeset)** — diagnostic fallback for problematic GPUs.

**Non-destructive live boot:** The Live ISO masks `systemd-gpt-auto-generator` and stores journal logs in RAM, guaranteeing that booting the live environment never auto-mounts or modifies files on your internal hard drive.

## Install with Beonux Calamares or CLI

Once on the live Niri + Beonux Shell desktop:

- **Graphical Installer (`beonux-calamares`):** Launch **Install Beonux OS** from the Super+Space launcher. Calamares automatically detects `znver4` vs `x86-64-v3` and Apple T2 hardware, formats Btrfs with `zstd:1` compression and a dedicated `@ai_models` (`/var/lib/ai-models`) subvolume, optionally configures LUKS2 encryption, and installs Niri + Beonux Shell.
- **Immutable Image CLI (`beonux-install`):** To write a pre-built verified EROFS + `dm-verity` A/B disk image directly:

```bash
beonux-install --detect
sudo beonux-install --disk /dev/nvme0n1
```

Continue to [First steps & shortcuts](/quickstart/) after rebooting into your new system.
