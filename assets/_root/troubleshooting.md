# Something wrong? Start here.

> Read what went wrong, go back to the version that worked, fix a dark screen or reset the desktop.

## Read boot error logs

Press **Esc** during the boot splash to watch live startup lines. After you log in, check failed units and boot errors in Terminal:

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Start the version that worked

Hold **Space** as the computer starts. A list opens: choose the previous version of Beonux. Once you have signed in, make that version the one that starts:

```bash
beonux-update --keep
```

## Fix a blank screen

If the screen stays dark after an update, [start the version that worked](#start-the-version-that-worked). If it was dark from the first start, try another port or cable for the screen. NVIDIA cards are not supported yet.

Can you open a terminal with **Super + Enter**? Then look for the graphics chip, and read what the desktop wrote:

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
