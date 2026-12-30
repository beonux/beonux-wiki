# Install Beonux

> Boot Beonux live from a USB stick without changing your disk, then install in minutes.

## What you need

Install Beonux on a real computer rather than in a virtual machine. You need 30 GB of disk space and an 8 GB USB stick.

We advise 8 GB of memory, and we test with 4 GB in a virtual machine. NVIDIA's own driver is not included yet, and no NVIDIA card has been tried.

**On a PC with Windows, do this first.** Find your BitLocker recovery key and keep it somewhere other than this PC. Then [add the Beonux key once](#add-the-beonux-key-once).

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell or newer; Intel Macs are not tested yet) | AMD Ryzen Zen 4 (`znver4`) or newer Intel |
| Memory | 4 GB (the least we test) | 8 GB or more |
| Graphics | Intel or AMD | Intel or AMD |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 8 GB USB 3.0 | 16 GB USB 3.0 |
| Network | Internet for online install | Wired LAN or Wi-Fi |

## Check the file you downloaded

Once the release is out, open the [Beonux releases](https://github.com/beonux/beonux-core/releases). Take four files: the system for your processor, `SHA256SUMS`, `SHA256SUMS.asc` and [our public key](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub). Put them in one folder. On Linux, open a terminal there and type:

```bash
gpg --import beonux-release.pub
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum --ignore-missing -c SHA256SUMS
```

The answer to the second line names a key. Its fingerprint must be this one. The release page of beonux.com shows it too. Stop if the two differ.

```text
E6A8 C8FD EBD4 A081 C22C
58F9 6BA7 11AF 81E1 56AE
```

GnuPG also warns that it does not know this key yet. That is normal. On Windows or a Mac, follow the [steps on beonux.com](https://beonux.com/release/#verify).

## Flash a USB stick

On Windows or a Mac, follow the [USB guide on beonux.com](https://beonux.com/live-usb/#usb). The commands below are for Linux.

**This erases everything on the drive you name, and nothing asks you again.** The first line lists your drives. Find the stick by its size and model. Then put its name in place of /dev/sdX.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
image=beonux-v3_0.0.1.raw.zst
zstd -dc "$image" | sudo dd of=/dev/sdX bs=4M iflag=fullblock conv=fsync status=progress
```

## Add the Beonux key once

Secure Boot lets your PC start only what it knows. It doesn’t know Beonux yet, so you add our key to its list. You do this once. Secure Boot stays on, and Windows keeps its own keys.

**Before you start.** On a PC with Windows, find your [BitLocker recovery key](https://support.microsoft.com/en-us/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6). Keep it somewhere other than this PC. Windows can ask for it after this change.

1. Put the Beonux stick in. Start your PC and open its startup settings.
2. Open **Secure Boot**, then the page with its keys.
3. Find the list called **db** or **Authorized Signatures**. Some menus show it only after you choose **Custom**.

   ![The list on our test computer. It offers to add a key, Enroll Signature, or to delete one.](https://cloudcdn.pro/beonux/v1/images/home/key-list-0.0.1.webp)

4. Choose to add a key from a file. On the Beonux stick, open the folder **beonux-key** and choose **beonux.cer**.

   ![The folder beonux-key on our test computer. The file beonux.cer is chosen.](https://cloudcdn.pro/beonux/v1/images/home/key-file-0.0.1.webp)

5. Save the change and restart. Our test computer calls this **Commit Changes and Exit**.

   ![Beonux after the restart, with Secure Boot on. It shows the time and asks for the password.](https://cloudcdn.pro/beonux/v1/images/home/key-start-0.0.1.webp)

**Still refused?** The menu may have taken another file without a word. Go back and choose **beonux.cer** once more.

**Add, never replace.** The keys that are already there start Windows, and some graphics cards need them to show a picture.

Does your menu offer only to delete or replace them, or has it no such list? This computer cannot start Beonux 0.0.1 yet. Leave without saving; nothing has changed.

**To take the key out again,** open the same list, find the line “Beonux Secure Boot” and delete it. Read the name first, because some menus delete at once and don’t ask. Leave the others. Beonux then no longer starts on this PC.

**What we tried.** The pictures come from a virtual computer. There we added the key, started Beonux and took the key out again. We haven’t tried it on a real PC yet.

Each maker names this menu in its own way, so yours will look different.

**On an Intel Mac with a T2 chip,** there is no way to add a key. See [Intel Macs with a T2 chip](/hardware/#intel-macs-with-a-t2-chip).

## Boot the live desktop

Select the USB stick in the UEFI boot menu. On an Intel Mac, hold Option at startup. Close the installer window to try the keyboard, display, sound and network. Leave internal volumes unmounted.

## Run the installer

Back up the destination disk first. Inspect the hardware, then start the guided installer. Check the drive name before confirming that you want to erase it.

```bash
beonux-install --detect
sudo beonux-install
```
