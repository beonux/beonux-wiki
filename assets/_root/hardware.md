# Mac and Zen 4 hardware

> Beonux is tested in virtual machines so far. This page says what to expect on a real Mac or PC.

## Apple MacBook Air 2019

Nobody has tested Beonux on this Mac yet. Keep macOS, and try the Live USB before you install anything. For an Intel MacBook Air 2019 (`MacBookAir8,2`), the steps should be:

1. Start macOS Recovery (**Cmd + R**) and open **Startup Security Utility**.
2. Set Secure Boot to **No Security** and allow USB boot.
3. Restart while holding **Option (Alt)** and pick **EFI Boot**.
4. Choose **Beonux Live (Apple Intel T2)** from the menu.

The drivers for a T2 Mac's own keyboard, trackpad and sound are in the system. Nobody has tried them on a real Mac yet, and the sound may be wrong. Keep a USB keyboard and mouse at hand. Wi-Fi needs files from your own macOS, and there is no tool to copy them yet.

## AMD Ryzen Zen 4 and newer

The `znver4` build is for PCs with an AMD Ryzen 7000, 8000 or 9000 processor. It needs AVX-512, and it has the open `amdgpu` and Mesa Vulkan drivers. No such PC has been tested with Beonux on its own disk yet.

## Sharp Retina and 4K screens

The startup screen loads `@2x` art on screens at or above `2200×1350`. The **b** mark then stays sharp on Retina and 4K screens. You can set per-screen scale in `~/.config/niri/config.kdl`.

## Connect Wi-Fi with iwd

Click the Wi-Fi tile in the Control Centre (**Super + Alt + Space**) to join a network. From Kitty, you can also use `iwctl`:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```
