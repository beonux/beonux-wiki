# Hardware compatibility

> First-class support for both Apple Intel T2 laptops (such as the 2019 MacBook Air) and modern AMD Ryzen Zen 4 desktops (such as the Geekom A9).

## Apple Intel T2 (MacBook Air 2019)

Beonux OS explicitly supports `x86-64-v3` Apple Intel T2 hardware (`MacBookAir8,2`, `MacBookPro15,*`, `MacBookPro16,*`):

1. Before booting the Live USB, open macOS **Startup Security Utility** (hold `Cmd + R` at boot), set **Secure Boot** to **No Security**, and enable **Allow booting from external or removable media**.
2. Hold **Option / Alt** on startup and select **EFI Boot**.
3. Pick **Beonux OS Live (Apple Intel T2)** (`02-beonux-t2.conf`) from the boot menu.
4. Both `beonux-calamares` (`beonux-calamares-hwdetect.sh`) and `beonux-install --detect` automatically identify Apple T2 DMI IDs, select the `x86-64-v3` package tier, and write `/etc/modules-load.d/beonux-apple-t2.conf` (`apple-bce`, `hid-apple`).

## AMD Ryzen Zen 4 (Geekom A9)

AMD Ryzen 7000/8000/9000 systems (including mini-PCs like the **Geekom A9**) are detected automatically via `AuthenticAMD` + `avx512f` + `avx512vl` CPU flags:

- Selects the `znver4` optimized image and package tier.
- Uses open-source `amdgpu` + Mesa RADV Vulkan drivers out of the box.
- Pairs cleanly with unified system RAM for local `llama.cpp` inference.

## Displays and HiDPI scaling

- `beonux-plymouth` automatically switches to `logo@2x.png` on panels at or above `2200×1350` (including the 2560×1600 Retina display on the 2019 MacBook Air and 4K monitors).
- Niri supports per-output fractional scaling directly in `~/.config/niri/config.kdl`.

## Wi-Fi (`iwd`) and Bluetooth

Beonux uses `systemd-networkd`, `systemd-resolved` (DNS-over-TLS), and `iwd` for fast, low-overhead wireless connectivity:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```

You can also connect graphically through the **Beonux Shell Control Centre** (`Super + A`).
