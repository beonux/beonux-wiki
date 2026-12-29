# Apps et conteneurs

> Prenez la plupart des applis dans la boutique. Pour les autres, un seul fichier, ou un espace Arch à part.

## Apps bureau en AppImage

Pour la plupart des apps, ouvrez **Bazaar**, la boutique, et cherchez un nom. Elle les installe depuis Flathub.

Les AppImages sont l'autre solution, car Beonux garde `/usr` en lecture seule. Chaque fichier sauve ses réglages dans vos dossiers XDG normaux.

Beonux inclut `fuse2` et `fuse3`. Posez votre `.AppImage` dans `~/Applications`, rendez-le exécutable et lancez-le :

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman et AUR via Distrobox

Besoin de `pacman` ou d'outils AUR ? Créez un conteneur Arch dans votre dossier perso avec Distrobox et Podman. Le système hôte reste intact.

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev
sudo pacman -Syu base-devel git
distrobox-export --app code
```

Les mises à jour Beonux ne touchent jamais vos conteneurs ni vos fichiers perso.

## Les apps qui ont besoin de X11

Beonux n'inclut pas X11, un ancien système d'affichage. Steam et les autres apps qui en dépendent ne s'ouvrent pas, quelle que soit la façon de les installer.

## Couches système sysext

Posez des images d'extension signées dans `/var/lib/extensions/`. Lancez `systemd-sysext` pour les lier sur `/usr` sans casser les slots A/B.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
