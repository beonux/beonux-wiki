# Install Beonux

> Boot Beonux live from a USB stick without changing your disk, then install in minutes.

## What you need

Install Beonux on real hardware for best speed and clean GPU drivers. You need at least 3 GB of RAM, 30 GB of disk space, and an 8 GB USB drive. For daily work, use 8 GB of RAM and a 50 GB SSD or NVMe drive.

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell+ or MacBook Air 2019) | AMD Ryzen Zen 4 (`znver4`) or newer Intel |
| RAM | 3 GB | 8 GB or more |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 8 GB USB 3.0 | 16 GB USB 3.0 |
| Network | Internet for online install | Wired LAN or Wi-Fi |

## Check the ISO hash

Always check the SHA-256 hash before you write the ISO to USB. This proves your file matches the official release.

```bash
shasum -a 256 -c beonux-live-0.0.1-x86_64.iso.sha256
./scripts/verify-iso.sh beonux-live-0.0.1-x86_64.iso
```

## Flash a USB stick

Pick the flashing tool for your current OS. On Linux, list your drives first so you pick the right device.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh beonux-live-0.0.1-x86_64.iso /dev/sdX
```

On Windows, use Rufus in ISO mode or balenaEtcher. On macOS, use balenaEtcher. You can also drop the ISO file right onto a Ventoy drive.

## Boot the live desktop

Open your UEFI boot menu at power-on and pick your USB stick. On an Intel Mac, hold Option (Alt) as the Mac turns on.

The live menu gives you four boot choices:

1. **Beonux Live (CachyOS BORE)** for most AMD and Intel PCs.
2. **Beonux Live (Apple Intel T2)** for the 2019 MacBook Air.
3. **Beonux Live (LTS kernel)** for older or picky parts.
4. **Beonux Live (Safe graphics)** if your screen stays blank.

The live ISO never mounts your internal disk on boot. It keeps logs in RAM so you can test Beonux with zero risk.

## Run the installer

Open the launcher with **Super + Space** and click **Install Beonux OS**. `beonux-install` checks for `x86-64-v3`, verifies an unused target disk, and checks SHA-256 sums. A guided `beonux-calamares` profile also supports custom Btrfs and LUKS2 encryption.

Prefer the command line for a pre-built A/B disk image? Run `beonux-install`:

```bash
beonux-install --detect
sudo beonux-install --disk /dev/nvme0n1
```

Next, read [First steps](/quickstart/) to learn your key desktop shortcuts.
