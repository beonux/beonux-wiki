# Mac and Zen 4 hardware

> Beonux is tested in virtual machines so far. This page says what to expect on a real Mac or PC.

## Apple MacBook Air 2019

Nobody has tested Beonux on this Mac yet. Keep macOS, and try the Live USB before you install anything. For an Intel MacBook Air 2019 (`MacBookAir8,2`), the steps should be:

1. Start macOS Recovery (**Cmd + R**) and open **Startup Security Utility**.
2. Set Secure Boot to **No Security** and allow USB boot.
3. Restart while holding **Option (Alt)** and pick **EFI Boot**.
4. Choose **Beonux Live (Apple Intel T2)** from the menu.

The installed system does not yet have the driver (`apple-bce`) for the keyboard, trackpad and sound inside a T2 Mac, so you need a USB keyboard and mouse. It has no Wi-Fi files for these Macs either, because Apple does not let others share them.

## AMD Ryzen Zen 4 and newer

The `znver4` build is for PCs with an AMD Ryzen 7000, 8000 or 9000 processor. It needs AVX-512, and it has the open `amdgpu` and Mesa Vulkan drivers. No such PC has been tested with Beonux on its own disk yet.

## Sharp Retina and 4K screens

The Beonux boot splash loads crisp `@2x` art on screens at or above `2200×1350`. This keeps the **b** mark razor-sharp on MacBook Retina screens and 4K monitors. You can set per-screen scale in `~/.config/niri/config.kdl`.

## Connect Wi-Fi with iwd

Click the Wi-Fi tile in the Control Centre (**Super + A**) to join a network. From Kitty, you can also use `iwctl`:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```
