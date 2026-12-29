# Update. Change your mind. Go back.

> Beonux keeps two copies of the system. An update goes into the spare one, so the version you know is still there.

## How the disk splits data

Beonux keeps system files apart from your personal files and large AI models. Your `/usr` folder stays read-only on EROFS with SHA-256 `dm-verity` checks.

| Volume | Format | Mount | What lives there |
| --- | --- | --- | --- |
| EFI | `vfat` (1 GB) | `/efi` | `systemd-boot` and the signed startup files |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Read-only OS images |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Your files, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman data |
| `@ai_models` | `Btrfs` (no copy-on-write) | `/var/lib/ai-models` | Large GGUF model files |

Because AI models sit in `@ai_models`, OS rollbacks never delete or re-copy multi-GB weights.

## Run an atomic update

No version is out yet, so there is nothing to update to today. Later, open **System Settings**, **General**, then **Updates**. Choose **Look now**, then **Install**, and restart to try the new version.

In a terminal, `beonux-update --try-once` does the same.

For specialists, there is `beonux-upgrade`. It checks each file and fills the spare copy while you work.

```bash
beonux-upgrade status
beonux-upgrade check
sudo beonux-upgrade update
```

Nothing changes in the version you are using until you restart.

## Roll back a bad boot

After a restart, Beonux checks that the new version works before it keeps it. If the screen hangs, turn the PC off and on yourself.

A version from `beonux-upgrade update` gets three starts. If all three fail, Beonux starts the old one.

A version from `beonux-update --try-once` gets one start only. The next restart brings the old version back. To keep the new one, run `beonux-update --keep`.

You can also roll back by hand any time:

```bash
sudo beonux-upgrade rollback
```

## Refresh the recovery slot

Update the on-disk recovery image with full SHA-256 checks:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
