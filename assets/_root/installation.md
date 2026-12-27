# Install Beonux

> Boot Beonux live from a USB stick without changing your disk, then install in minutes.

## What you need

Install Beonux on real hardware for best speed and clean GPU drivers. You need at least 3 GB of RAM, 30 GB of disk space, and an 8 GB USB drive. For daily work, use 8 GB of RAM and a 50 GB SSD or NVMe drive.

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell or newer; Intel Macs are not tested yet) | AMD Ryzen Zen 4 (`znver4`) or newer Intel |
| RAM | 3 GB | 8 GB or more |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 8 GB USB 3.0 | 16 GB USB 3.0 |
| Network | Internet for online install | Wired LAN or Wi-Fi |

## Check the ISO hash

Find your CPU tier on [Beonux ISO releases](https://github.com/beonux/beonux-iso/releases) once the release is available. Download the ISO and its .sha256 and .sig files. Confirm the public key fingerprint with the project through an independent channel. From the matching beonux-iso checkout, run the following command.

```bash
iso=beonux-desktop-0.0.1-x86_64-beonux-v3.iso
key=/path/to/trusted-release.pub
./scripts/verify-iso.sh "$iso" --pubkey "$key"
```

## Flash a USB stick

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
