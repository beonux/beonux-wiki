# Beonux on your computer

> Beonux is tested in virtual machines so far. This page says what to expect on a real Mac or PC.

## PCs with Intel or AMD

There is one Beonux file for all of them. Your PC needs an Intel Core processor from 2013 or later, or an AMD Ryzen. The drivers for Intel and AMD graphics are inside. NVIDIA cards are not supported yet.

Nobody has installed Beonux on the disk of a real PC yet. Start from the USB stick first, and try your own screen, sound and Wi-Fi.

## Intel Macs with a T2 chip

Nobody has tried Beonux on one of these Macs yet. Keep macOS, and try Beonux from a USB stick before you install anything.

Many Macs from 2018 to 2020 have Apple’s T2 chip. As it comes, it starts only macOS and Windows. You change that once:

1. Start the Mac while you hold **Cmd + R**, and enter your macOS password.
2. In the menu bar, open **Utilities**, then **Startup Security Utility**.
3. Choose **No Security**, and allow booting from external media.
4. Restart, hold **Option**, and choose the USB stick.

**What No Security means:** your Mac no longer checks what starts, and that includes macOS. Somebody with your Mac in hand could start another system on it.

**To undo it:** open the same window, choose **Full Security** and disallow external media. macOS starts as before, and Beonux no longer does. Apple explains [each setting](https://support.apple.com/en-gb/102522).

Wi-Fi needs files that belong to Apple. A [small script](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) copies them from your macOS to the USB stick, so run it before you erase macOS. The speakers may sound wrong, and Touch ID does not work. Keep a USB keyboard and mouse at hand.

## Sharp Retina and 4K screens

The startup screen loads `@2x` art on screens at or above `2200×1350`. The **b** mark then stays sharp on Retina and 4K screens. You can set per-screen scale in `~/.config/niri/config.kdl`.

## Connect Wi-Fi with iwd

Click the Wi-Fi tile in the Control Centre (**Super + Alt + Space**) to join a network. From Terminal, you can also use `iwctl`:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```
