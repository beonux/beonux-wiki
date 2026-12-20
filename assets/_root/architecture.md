# Safe A/B updates

> Beonux locks your core OS read-only, installs updates into a spare slot, and rolls back if boot fails.

## How the disk splits data

Beonux keeps system files apart from your personal files and large AI models. Your `/usr` folder stays read-only on EROFS with SHA-256 `dm-verity` checks.

| Volume | Format | Mount | What lives there |
| --- | --- | --- | --- |
| EFI | `vfat` (2 GB) | `/efi` | `systemd-boot` and signed UKIs |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Read-only OS images |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Your files, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman data |
| `@ai_models` | `Btrfs` (`nodatacow`) | `/var/lib/ai-models` | Large GGUF model files |

Because AI models sit in `@ai_models`, OS rollbacks never delete or re-copy multi-GB weights.

## Run an atomic update

`beonux-upgrade` is a small Rust tool that checks hashes and updates your spare slot while you keep working.

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Nothing changes on your live slot until you reboot.

## Roll back a bad boot

On reboot, `beonux-health.service` checks your core services and read-only `/usr` before blessing the new slot. If a new build fails three times, the boot loader picks your last good slot.

You can also roll back by hand any time:

```bash
sudo beonux-upgrade rollback
```

## Refresh the recovery slot

Update the on-disk recovery image with full SHA-256 checks:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
