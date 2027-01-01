# La mise à jour se met à côté.

> Beonux garde deux copies du système. La mise à jour va dans celle de rechange, et la version que vous connaissez reste là.

## Découpage du disque

Beonux sépare les fichiers système des vôtres. Le dossier `/usr` reste en lecture seule sur EROFS avec contrôle SHA-256 `dm-verity`.

| Volume | Format | Point | Contenu |
| --- | --- | --- | --- |
| EFI | `vfat` (1 Go) | `/efi` | `systemd-boot` et les fichiers de démarrage signés |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Images OS en lecture seule |
| Votre partie | `Btrfs` | `/` | Vos fichiers dans `/home`, les réglages dans `/etc`, les journaux et conteneurs dans `/var` |

Une mise à jour change `/usr` et les fichiers qui le démarrent. Votre partie du disque reste telle quelle.

## Lancer une mise à jour

Aucune version n’est encore sortie : il n’y a rien à mettre à jour aujourd’hui. Plus tard, ouvrez **Paramètres système**, **Général**, puis **Mises à jour**. Choisissez **Chercher maintenant**, puis **Installer**, et redémarrez pour essayer la nouvelle version.

Dans un terminal, `beonux-update --try-once` fait la même chose.

Pour les spécialistes, il y a `beonux-upgrade`. Il contrôle chaque fichier et remplit la copie libre pendant que vous travaillez.

```bash
sudo beonux-upgrade status
sudo beonux-upgrade check
sudo beonux-upgrade apply
```

Votre session active ne bouge pas avant le prochain redémarrage.

## Si elle ne démarre pas

Si une nouvelle version ne démarre pas, l’ordinateur lance la précédente. Nous l’avons testé dans des machines virtuelles.

Si l’écran reste figé, éteignez le PC, puis rallumez-le. Le manuel [Mises à jour](/fr/manuals/upgrade/) explique chaque commande.
