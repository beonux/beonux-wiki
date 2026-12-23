# Mises à jour A/B

> Beonux verrouille le système, met à jour un slot libre et revient en arrière seul.

## Découpage du disque

Beonux sépare les fichiers système de vos données et de vos gros modèles IA. Le dossier `/usr` reste en lecture seule sur EROFS avec contrôle SHA-256 `dm-verity`.

| Volume | Format | Point | Contenu |
| --- | --- | --- | --- |
| EFI | `vfat` (2 Go) | `/efi` | `systemd-boot` et noyaux UKI |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Images OS en lecture seule |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Vos fichiers, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman |
| `@ai_models` | `Btrfs` (`nodatacow`) | `/var/lib/ai-models` | Gros modèles GGUF |

Comme vos modèles vivent dans `@ai_models`, un retour arrière ne les efface jamais.

## Lancer une mise à jour

`beonux-upgrade` est un outil Rust léger qui contrôle les hash et remplit le slot libre pendant que vous travaillez.

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Votre session active ne bouge pas avant le prochain redémarrage.

## Revenir en arrière

Au boot, `beonux-health.service` vérifie les services clés avant de valider le nouveau slot. Après trois échecs, le chargeur repart tout seul sur l'ancien slot sain.

Vous pouvez aussi revenir à la main :

```bash
sudo beonux-upgrade rollback
```

## Mettre à jour la partition secours

Actualisez la partition de secours avec contrôle SHA-256 :

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
