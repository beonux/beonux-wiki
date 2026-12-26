# Fix common issues

> Check boot logs, roll back a broken slot, fix display glitches, or reset your desktop files fast.

## Read boot error logs

Press **Esc** during the boot splash to watch live startup lines. After you log in, check failed units and boot errors in Kitty:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Boot your last good slot

Hold **Space** at power-on to open the `systemd-boot` menu. Pick your last working Beonux entry or **Beonux Recovery**. Once logged in, pin that slot:

```bash
beonux-upgrade slots
sudo beonux-upgrade rollback
```

## Fix a blank screen

On the Live USB, pick **Beonux Live (Safe graphics)** if the screen stays dark. On a 2019 MacBook Air, always pick the **Apple Intel T2** entry so Mac drivers load.

Check GPU devices and shell logs with:

```bash
ls -la /dev/dri
journalctl --user -u dms.service -b
```

## Reset your desktop settings

Beonux keeps clean defaults inside read-only `/usr/share/beonux`. Move any broken file aside and run the first-login script to get a fresh copy:

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
