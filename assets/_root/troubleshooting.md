# Troubleshooting & recovery

> Step-by-step recovery procedures for boot failures, graphics issues, Wi-Fi setup, and resetting user desktop settings.

## Inspecting current-boot errors

Press **Esc** during the Plymouth splash screen to view live systemd startup logs, or run from Kitty / TTY:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Rolling back an OS update

If a new OS update fails health checks, `systemd-boot` automatically falls back after 3 failed attempts. To roll back manually:

1. Hold **Space** during power-on to open the `systemd-boot` menu and pick the previous versioned UKI or **Beonux Recovery**.
2. Once booted, inspect slots and pin the previous slot with:

```bash
beonux-upgrade slots
sudo beonux-upgrade rollback
```

## Graphics and display issues

- On Live USB boot, select **Beonux OS Live (Safe graphics / nomodeset)** if the display stays black.
- On Apple Intel T2 MacBooks, always select **Beonux OS Live (Apple Intel T2)** so `apple-bce` and T2 PCI quirks load cleanly.
- Check active DRM devices with `ls -la /dev/dri` and compositor logs with `journalctl --user -u dms.service -b`.

## Resetting desktop defaults safely

Because `/usr/share/beonux` holds pristine read-only defaults and `beonux-first-login` only copies missing files, resetting any single component is as simple as moving your user file aside and re-running the seeder:

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
