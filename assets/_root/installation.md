# Install Beonux

> Boot Beonux live from a USB stick without changing your disk, then install in minutes.

## What you need

Install Beonux on a real computer rather than in a virtual machine. It must start with UEFI. You need 30 GB of disk space and a USB stick of 16 GB or more.

We advise 8 GB of memory, and we test with 4 GB in a virtual machine. NVIDIA cards are not supported yet.

**On a PC with Windows, do this first.** Find your BitLocker recovery key and keep it somewhere other than this PC. Then [add the Beonux key once](#add-the-beonux-key-once).

| Part | Minimum | Best choice |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel Haswell or newer; Intel Macs are not tested yet) | AMD Ryzen or Intel Core |
| Memory | 4 GB (the least we test) | 8 GB or more |
| Graphics | Intel or AMD, not NVIDIA yet | Intel or AMD |
| Disk | 30 GB | 50 GB+ SSD or NVMe |
| USB stick | 16 GB | 16 GB or more, USB 3.0 |
| Network | None to install | Wired LAN or Wi-Fi |

## Check the file you downloaded

Once the release is out, open the [Beonux releases](https://github.com/beonux/beonux-core/releases). Take four files: the image `beonux-v0.0.1.raw.xz`, `SHA256SUMS`, `SHA256SUMS.asc` and our public key, `beonux-release.pub`. Put them in one folder. On Linux, open a terminal there and type:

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

The list has a second signature, meant to hold against quantum computers as well. To check both, see [Check who signed it](https://github.com/beonux/beonux-core/blob/e42d34ae2e7c83e36478153ef6f44c7c6c7c746f/docs/VERIFYING.md).

Does your virtual machine ask for an .iso? Take `beonux-v0.0.1.iso.xz` instead: it is the same file under another name.

Unpack it, and you get one file: `beonux-v0.0.1.iso`. Choose it as the disc image, and choose UEFI. What you change there is gone when you turn the machine off.

## Write the USB stick

On Windows or a Mac, follow the [USB guide on beonux.com](https://beonux.com/live-usb/#usb). The commands below are for Linux.

**This erases everything on the drive you name, and nothing asks you again.** The first line lists your drives. Find the stick by its size and model. Then put its name in place of /dev/sdX.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
image=beonux-v0.0.1.raw.xz
xz -dc "$image" | sudo dd of=/dev/sdX bs=4M iflag=fullblock conv=fsync status=progress
```

## Add the Beonux key once

Secure Boot lets your PC start only what it knows. It doesn’t know Beonux yet, so you add our key to its list. You do this once. Secure Boot stays on, and Windows keeps its own keys.

Is Secure Boot off already, or does your computer have none? Then leave out this part.

**Before you start.** On a PC with Windows, find your [BitLocker recovery key](https://support.microsoft.com/en-us/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6). Keep it somewhere other than this PC. Windows can ask for it after this change.

1. Put the Beonux stick in. Start your PC and open its startup settings, which many call BIOS. Press the key that the screen names, often F2 or Delete.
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

## Start from the stick

Switch the computer on with the stick in, and open its startup menu. On most PCs you press F12, F11, F9 or Escape at once. On an Intel Mac, hold Option. Then choose the stick.

Type the password `beonux`. The screen then asks for a new one, twice. It is for the stick only.

The stick starts in English, with a US keyboard. On another keyboard, some letters and signs of your new password are elsewhere.

To change both, open **System Settings**. **Layout** is under Keyboard, and **Language** under General. The language changes when you sign in again.

Try the keyboard, display, sound and network. Your disk stays as it is until you install. **What you save on the stick is not encrypted.** Use it to try and to install, not to work.

To see whether Beonux fits this computer, open a terminal and type the line below. It asks for your password, and for the disk if there are several. It checks the stick, names the disk and changes nothing.

```bash
sudo beonux-install --dry-run
```

## Run the installer

**This erases the whole disk, with every system and every file on it, Windows too.** Back up first. Plug a laptop in, and keep paper and a pen ready.

Press **Install Beonux** in the welcome window, or open it from the launcher. In a terminal, type `sudo beonux-install`. It then asks you, step by step:

1. **Your password.** The one you chose on the stick. A check of the stick follows and takes a minute or two.
2. **The disk.** You choose if there are several, or if the only one is on a USB cable. Each shows its number, size and name.
3. **The keyboard.** Type its short name, such as `us`, `gb`, `fr` or `de`. Then type some letters to try it. If they came out right, press Return. If not, type `no` and choose again.
4. **A passphrase, twice.** It opens the disk at every start. Use at least 8 characters, without accents, and without `^`, `` ` `` or `~`.
5. **The last question.** It names the disk again. Type `ERASE`, in capital letters, to begin. Any other answer stops, and nothing has changed.
6. **The writing.** It takes some minutes, and you cannot stop it. Keep the window open.
7. **The recovery key.** Write it on paper, then type it back. You have five tries.

When it says “Beonux is installed”, take the stick out and restart.

**Closed the window too early?** The writing goes on, but you never see the recovery key. Wait until it is done, then install again to get a new one.

### Start from your disk

Type the passphrase of the disk. The computer checks it for some seconds. If it was wrong, wait until the field is back.

Then sign in with the password `beonux`, and choose a new one. The one from the stick did not come along.

Your files and settings stay on the stick. Only the language and the keyboard come along, and the Wi-Fi files on a Mac.

**Keep the recovery key somewhere safe.** It opens the disk if you forget the passphrase. Type it in the same field, in small letters and with its dashes. If you lose both, nobody can open it.

**Don’t copy the stick to a disk by hand.** The computer could not tell the two apart. The installer gives each disk its own numbers.
