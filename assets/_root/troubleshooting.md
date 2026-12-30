# Something wrong? Start here.

> Read what went wrong, go back to the version that worked, fix a dark screen or reset the desktop.

## Read boot error logs

Press **Esc** during the boot splash to watch live startup lines. After you log in, check failed units and boot errors in Kitty:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Start the version that worked

Hold **Space** as the computer starts. A list opens: choose the previous Beonux entry, or **Beonux Recovery**. Once you have signed in, make that version the one that starts:

```bash
beonux-upgrade status
sudo beonux-upgrade rollback
```

## Fix a blank screen

On the Live USB, pick **Beonux Live (Safe Graphics / nomodeset)** if the screen stays dark. On a 2019 MacBook Air, always pick the **Apple T2** entry so Mac drivers load.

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
