# Install Beonux

> Boot Beonux live from a USB stick without changing your disk, then install in minutes.

## What you need

Install Beonux on a real computer rather than in a virtual machine. You need 30 GB of disk space and an 8 GB USB stick.

We advise 8 GB of memory, and we test with 4 GB in a virtual machine. NVIDIA's own driver is not included yet, and no NVIDIA card has been tried.

**On a PC with Windows, do this first.** Find your BitLocker recovery key and keep it somewhere other than this PC. Then turn Secure Boot off, because Beonux is not signed for it.

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell or newer; Intel Macs are not tested yet) | AMD Ryzen Zen 4 (`znver4`) or newer Intel |
| Memory | 4 GB (the least we test) | 8 GB or more |
| Graphics | Intel or AMD | Intel or AMD |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 8 GB USB 3.0 | 16 GB USB 3.0 |
| Network | Internet for online install | Wired LAN or Wi-Fi |

## Check the file you downloaded

This is the fingerprint of [our public key](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub). The release page of beonux.com shows it too. Stop if the two differ.

```text
E6A8 C8FD EBD4 A081 C22C 58F9 6BA7 11AF 81E1 56AE
```

Find your CPU tier on [Beonux ISO releases](https://github.com/beonux/beonux-iso/releases) once the release is available. Download the ISO and its .sha256 and .sig files. From the matching beonux-iso checkout, run the following command.

```bash
iso=beonux-desktop-0.0.1-x86_64-beonux-v3.iso
key=/path/to/trusted-release.pub
./scripts/verify-iso.sh "$iso" --pubkey "$key"
```

## Flash a USB stick

On Windows or a Mac, follow the [USB guide on beonux.com](https://beonux.com/live-usb/#usb). The commands below are for Linux.

Identify the USB stick by its size and model. Replace /dev/sdX with the whole USB device. Writing the ISO erases that stick.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh --iso "$iso" --device /dev/sdX --pubkey "$key"
```

## Boot the live desktop

Select the USB stick in the UEFI boot menu. On an Intel Mac, hold Option at startup. Close the installer window to try the keyboard, display, sound and network. Leave internal volumes unmounted.

## Run the installer

Back up the destination disk first. Inspect the hardware, then start the guided installer. Check the drive name before confirming that you want to erase it.

```bash
beonux-install --detect
sudo beonux-install
```
