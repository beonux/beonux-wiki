# Mettez à jour. Changez d'avis. Revenez.

> Beonux garde deux copies du système. La mise à jour va dans celle de rechange, et la version que vous connaissez reste là.

## Découpage du disque

Beonux sépare les fichiers système de vos données et de vos gros modèles IA. Le dossier `/usr` reste en lecture seule sur EROFS avec contrôle SHA-256 `dm-verity`.

| Volume | Format | Point | Contenu |
| --- | --- | --- | --- |
| EFI | `vfat` (1 Go) | `/efi` | `systemd-boot` et les fichiers de démarrage signés |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Images OS en lecture seule |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Vos fichiers, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman |
| `@ai_models` | `Btrfs` (sans copie sur écriture) | `/var/lib/ai-models` | Gros modèles GGUF |

Comme vos modèles vivent dans `@ai_models`, un retour arrière ne les efface jamais.

## Lancer une mise à jour

Aucune version n'est encore sortie : il n'y a rien à mettre à jour aujourd'hui. Plus tard, ouvrez **Paramètres système**, **Général**, puis **Mises à jour**. Choisissez **Chercher maintenant**, puis **Installer**, et redémarrez pour essayer la nouvelle version.

Dans un terminal, `beonux-update --try-once` fait la même chose.

Pour les spécialistes, il y a `beonux-upgrade`. Il contrôle chaque fichier et remplit la copie libre pendant que vous travaillez.

```bash
beonux-upgrade status
beonux-upgrade check
sudo beonux-upgrade update
```

Votre session active ne bouge pas avant le prochain redémarrage.

## Revenir en arrière

Après un redémarrage, Beonux vérifie que la nouvelle version marche avant de la garder. Si l'écran reste figé, éteignez puis rallumez le PC.

Une version venue de `beonux-upgrade update` a droit à trois démarrages. S'ils échouent tous, Beonux lance l'ancienne.

Une version venue de `beonux-update --try-once` n'a droit qu'à un démarrage. Au redémarrage suivant, l'ancienne revient. Pour garder la nouvelle, lancez `beonux-update --keep`.

Vous pouvez aussi revenir à la main :

```bash
sudo beonux-upgrade rollback
```

## Mettre à jour la partition secours

Actualisez la partition de secours avec contrôle SHA-256 :

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
