# An update goes beside, not over.

> Beonux keeps two copies of the system. An update goes into the spare one, so the version you know is still there.

## How the disk splits data

Beonux keeps system files apart from your own. Your `/usr` folder stays read-only on EROFS with SHA-256 `dm-verity` checks.

| Volume | Format | Mount | What lives there |
| --- | --- | --- | --- |
| EFI | `vfat` (1 GB) | `/efi` | `systemd-boot` and the signed startup files |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Read-only OS images |
| Your part | `Btrfs` | `/` | Your files in `/home`, settings in `/etc`, logs and containers in `/var` |

An update changes `/usr` and the files that start it. Your part of the disk stays as it is.

## Run an atomic update

No version is out yet, so there is nothing to update to today. Later, open **System Settings**, **General**, then **Updates**. Choose **Look now**, then **Install**, and restart to try the new version.

In a terminal, `beonux-update --try-once` does the same.

For specialists, there is `beonux-upgrade`. It checks each file and fills the spare copy while you work.

```bash
sudo beonux-upgrade status
sudo beonux-upgrade check
sudo beonux-upgrade apply
```

Nothing changes in the version you are using until you restart.

## If a new version does not start

If a new version does not start, the computer starts the one before. We have tested this in virtual computers.

If the screen hangs, turn the PC off and on yourself. What each command does stands in the manual of [Updates](/manuals/upgrade/).
