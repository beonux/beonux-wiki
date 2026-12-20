# Installer Beonux

> Testez Beonux sur clé USB sans toucher à votre disque, puis installez vite.

## Ce qu'il vous faut

Installez Beonux sur un vrai PC pour un GPU fluide et un son net. Prévoyez 3 Go de RAM, 30 Go de disque et une clé USB de 8 Go. Pour un usage fluide, visez 8 Go de RAM et un SSD de 50 Go.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel ou MacBook Air 2019) | AMD Ryzen Zen 4 (`znver4`) |
| RAM | 3 Go | 8 Go ou plus |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 8 Go USB 3.0 | 16 Go USB 3.0 |
| Réseau | Web pour l'install en ligne | Câble ou Wi-Fi |

## Vérifier le hash ISO

Contrôlez toujours la somme SHA-256 avant de graver la clé USB. Cela prouve que le fichier vient bien du projet.

```bash
shasum -a 256 -c beonux-live-0.0.1-x86_64.iso.sha256
./scripts/verify-iso.sh beonux-live-0.0.1-x86_64.iso
```

## Graver la clé USB

Choisissez l'outil adapté à votre OS actuel. Sous Linux, listez vos disques avant de copier l'ISO :

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh beonux-live-0.0.1-x86_64.iso /dev/sdX
```

Sous Windows, utilisez Rufus en mode ISO ou balenaEtcher. Sous macOS, prenez balenaEtcher. Vous pouvez aussi poser l'ISO sur une clé Ventoy.

## Lancer la session Live

Ouvrez le menu UEFI au démarrage et choisissez votre clé USB. Sur un Mac Intel, gardez la touche Option (Alt) enfoncée.

Le menu Live offre quatre choix :

1. **Beonux Live (CachyOS BORE)** pour la plupart des PC AMD et Intel.
2. **Beonux Live (Apple Intel T2)** pour le MacBook Air 2019.
3. **Beonux Live (noyau LTS)** pour un vieux PC.
4. **Beonux Live (mode graphique sûr)** si l'écran reste noir.

L'ISO Live ne monte jamais votre disque interne. Les logs restent en RAM pour un test sans risque.

## Lancer l'installateur

Ouvrez le lanceur avec **Super + Espace** puis cliquez sur **Install Beonux OS**. `beonux-install` vérifie `x86-64-v3`, valide un disque entier libre et contrôle le SHA-256. Un profil `beonux-calamares` existe aussi pour Btrfs et le chiffrement LUKS2.

En terminal, utilisez `beonux-install` pour écrire une image A/B prête :

```bash
beonux-install --detect
sudo beonux-install --disk /dev/nvme0n1
```

Lisez ensuite [Premiers pas](/fr/quickstart/) pour les touches utiles.
