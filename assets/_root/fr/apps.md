# Apps et conteneurs

> Lancez vos apps en AppImage et utilisez AUR dans Distrobox.

## Apps bureau en AppImage

Beonux garde `/usr` en lecture seule. Le format AppImage garde vos apps simples et portables. Chaque fichier sauve ses réglages dans vos dossiers XDG normaux.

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

## Couches système sysext

Posez des images d'extension signées dans `/var/lib/extensions/`. Lancez `systemd-sysext` pour les lier sur `/usr` sans casser les slots A/B.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
