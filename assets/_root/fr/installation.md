# Installer Beonux

> Essayez Beonux depuis une clé USB, sans toucher à votre disque. Installez-le ensuite s'il vous convient.

## Ce qu'il vous faut

Installez Beonux sur un vrai ordinateur plutôt que dans une machine virtuelle. Prévoyez 30 Go de disque et une clé USB de 8 Go.

Nous conseillons 8 Go de mémoire, et nous testons avec 4 Go dans une machine virtuelle. Le pilote de NVIDIA n'est pas encore inclus, et aucune carte NVIDIA n'a été essayée.

**Sur un PC avec Windows, commencez par ceci.** Trouvez votre clé de récupération BitLocker et gardez-la ailleurs que sur ce PC. Désactivez ensuite Secure Boot, car Beonux n'est pas signé pour lui.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel ; Mac Intel pas encore testés) | AMD Ryzen Zen 4 (`znver4`) |
| Mémoire | 4 Go (le minimum testé) | 8 Go ou plus |
| Carte graphique | Intel ou AMD | Intel ou AMD |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 8 Go USB 3.0 | 16 Go USB 3.0 |
| Réseau | Connexion Internet pour l'installation en ligne | Câble ou Wi-Fi |

## Vérifier le fichier téléchargé

Voici l’empreinte de [notre clé publique](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub). La page des versions de beonux.com la montre aussi. Arrêtez-vous si les deux diffèrent.

```text
E6A8 C8FD EBD4 A081 C22C
58F9 6BA7 11AF 81E1 56AE
```

Dès la publication, téléchargez l’ISO de votre processeur et ses fichiers .sha256 et .sig depuis les [versions Beonux](https://github.com/beonux/beonux-iso/releases). Dans le dépôt beonux-iso, lancez cette commande.

```bash
iso=beonux-desktop-0.0.1-x86_64-beonux-v3.iso
key=/path/to/trusted-release.pub
./scripts/verify-iso.sh "$iso" --pubkey "$key"
```

## Écrire la clé USB

Sous Windows ou sur un Mac, suivez le [guide USB sur beonux.com](https://beonux.com/fr/live-usb/#usb). Les commandes ci-dessous sont pour Linux.

Identifiez votre clé USB par sa taille et son modèle. Remplacez /dev/sdX par la clé entière. Son contenu sera effacé.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh --iso "$iso" --device /dev/sdX --pubkey "$key"
```

## Lancer la session Live

Choisissez la clé dans le menu UEFI. Sur un Mac Intel, maintenez Option au démarrage. Fermez la fenêtre d’installation pour essayer le clavier, l’écran, le son et le réseau. Laissez les disques internes démontés.

## Lancer l'installateur

Sauvegardez le disque cible. Inspectez le matériel, puis lancez l’installation guidée. Vérifiez le nom du disque avant de confirmer son effacement.

```bash
beonux-install --detect
sudo beonux-install
```
