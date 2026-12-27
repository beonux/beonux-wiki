# Installer Beonux

> Testez Beonux sur clé USB sans toucher à votre disque, puis installez vite.

## Ce qu'il vous faut

Installez Beonux sur un vrai PC pour un GPU fluide et un son net. Prévoyez 3 Go de RAM, 30 Go de disque et une clé USB de 8 Go. Pour un usage fluide, visez 8 Go de RAM et un SSD de 50 Go.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel ; Mac Intel pas encore testés) | AMD Ryzen Zen 4 (`znver4`) |
| RAM | 3 Go | 8 Go ou plus |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 8 Go USB 3.0 | 16 Go USB 3.0 |
| Réseau | Web pour l'install en ligne | Câble ou Wi-Fi |

## Vérifier le hash ISO

Dès la publication, téléchargez l’ISO de votre processeur et ses fichiers .sha256 et .sig depuis les [versions Beonux](https://github.com/beonux/beonux-iso/releases). Vérifiez l’empreinte de la clé publique auprès du projet par un canal indépendant. Dans le dépôt beonux-iso, lancez cette commande.

```bash
iso=beonux-desktop-0.0.1-x86_64-beonux-v3.iso
key=/path/to/trusted-release.pub
./scripts/verify-iso.sh "$iso" --pubkey "$key"
```

## Graver la clé USB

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
