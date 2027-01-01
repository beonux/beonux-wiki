# Apps et conteneurs

> Prenez la plupart des apps dans la boutique. Pour les autres, un seul fichier, ou un espace Arch à part.

## Apps bureau en AppImage

Pour la plupart des apps, ouvrez **Bazaar**, la boutique, et cherchez un nom. Elle les installe depuis Flathub.

Les AppImages sont l’autre solution, car Beonux garde `/usr` en lecture seule. Chaque AppImage apporte ses propres bibliothèques et garde vos données dans les dossiers XDG habituels.

Beonux inclut `fuse2` et `fuse3`. Posez votre `.AppImage` dans `~/Applications`, rendez-le exécutable et lancez-le :

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman et AUR via Distrobox

Besoin de `pacman` ou d’outils AUR ? Créez un conteneur Arch dans votre dossier perso avec Distrobox et Podman. Le système hôte reste intact.

```bash
distrobox create --name dev --image docker.io/library/archlinux:latest
distrobox enter dev
```

Votre terminal est maintenant dans le conteneur. Installez-y vos outils. La dernière ligne ajoute l’éditeur Code à votre lanceur :

```bash
sudo pacman -Syu base-devel git code
distrobox-export --app code
```

Les mises à jour Beonux ne touchent jamais vos conteneurs ni vos fichiers perso.

## Les apps qui ont besoin de X11

Beonux n’inclut pas X11, un ancien système d’affichage. Steam et les autres apps qui en dépendent ne s’ouvrent pas, quelle que soit la façon de les installer.

## Couches système sysext

Posez des images d’extension signées dans `/var/lib/extensions/`. Lancez `systemd-sysext` pour les lier sur `/usr` sans reconstruire le système.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
