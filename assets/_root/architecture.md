# Immutable A/B & recovery

> How Beonux pairs a cryptographically verified read-only /usr with automatic A/B rollbacks and Btrfs user data snapshots.

## Storage and partition layout

Beonux separates verified OS binaries from mutable state and large local AI weights:

| Partition / Subvolume | Filesystem | Mount Point | Purpose |
| --- | --- | --- | --- |
| EFI System Partition | `vfat` (2 GiB) | `/efi` | `systemd-boot`, signed Unified Kernel Images (UKIs), and recovery UKI |
| `/usr` Slot A & Slot B | `EROFS` + `dm-verity` (SHA-256) | `/usr` | Read-only cryptographically verified OS image swapped atomically |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | User files, `~/Applications`, and Distrobox environments |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Mutable system state, Podman storage, and logs |
| `@ai_models` | `Btrfs` (`nodatacow,noatime`) | `/var/lib/ai-models` | Multi-GB GGUF weights kept isolated from OS rollbacks |

**dm-verity algorithm:** Per the systemd Discoverable Partitions Specification (`repart.d`), Beonux uses SHA-256 Merkle trees for `dm-verity` block verification of `/usr`.

## Atomic updates with `beonux-upgrade`

`beonux-upgrade` is a zero-dependency Rust utility (`#![forbid(unsafe_code)]`) managing A/B slot updates, SHA-256 manifest verification, and recovery partition refreshes:

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Updates download into the inactive slot in the background without disturbing your running desktop. On reboot, `systemd-boot` boots the new UKI with automatic boot-counting (`+3-0`).

## Automatic A/B rollback

After booting into a new slot, `beonux-health.service` runs before `systemd-bless-boot.service`:

- Verifies read-only `/usr` mount & `dm-verity` status.
- Verifies critical services (`nftables`, `greetd`, `systemd-networkd`, `systemd-resolved`).
- Only marks the slot as good once all health checks pass. If a new update fails to boot 3 times, `systemd-boot` automatically falls back to the previous known-good slot.

You can also trigger a manual rollback at any time:

```bash
sudo beonux-upgrade rollback
```

## Dedicated recovery partition

Refresh or verify the on-disk recovery environment atomically with:

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```

`beonux-upgrade` verifies the SHA-256 digest of the new recovery image before atomically replacing the active recovery entry and updating `beonux-recovery.conf`.
