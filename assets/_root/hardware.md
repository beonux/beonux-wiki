# Mac and Zen 4 hardware

> Beonux runs smoothly on Apple Intel T2 laptops and AMD Ryzen Zen 4 desktops right out of the box.

## Apple MacBook Air 2019

Nobody has tested Beonux on this Mac yet. Keep macOS, and try the Live USB before you install anything. For an Intel MacBook Air 2019 (`MacBookAir8,2`), the steps should be:

1. Start macOS Recovery (**Cmd + R**) and open **Startup Security Utility**.
2. Set Secure Boot to **No Security** and allow USB boot.
3. Restart while holding **Option (Alt)** and pick **EFI Boot**.
4. Choose **Beonux Live (Apple Intel T2)** from the menu.

Our installer spots Apple T2 Macs on its own. It picks the `x86-64-v3` build and loads `apple-bce` and `hid-apple` for your keyboard and trackpad.

## AMD Ryzen Zen 4 (Geekom A9)

On AMD Ryzen 7000, 8000, and 9000 PCs like the Geekom A9, Beonux spots AVX-512 flags and picks `znver4`. Open `amdgpu` and Mesa Vulkan drivers work right away with no extra setup.

## Sharp Retina and 4K screens

The Beonux boot splash loads crisp `@2x` art on screens at or above `2200×1350`. This keeps the **b** mark razor-sharp on MacBook Retina screens and 4K monitors. You can set per-screen scale in `~/.config/niri/config.kdl`.

## Connect Wi-Fi with iwd

Click the Wi-Fi tile in the Control Centre (**Super + A**) to join a network. From Kitty, you can also use `iwctl`:

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "YourNetwork"
```
