# Apps and containers

> Run AppImages right from your home folder and use AUR in Distrobox.

## Desktop apps with AppImage

Beonux keeps `/usr` read-only, so desktop apps run best as AppImages. Each AppImage brings its own libs and saves your data in normal XDG folders.

Both `fuse2` and `fuse3` come pre-installed. Drop any `.AppImage` file into `~/Applications`, mark it runnable, and launch it:

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR in Distrobox

Need full Arch `pacman` or AUR tools? Create an Arch box inside your home folder with Distrobox and Podman. Your host OS stays clean and safe.

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev
sudo pacman -Syu base-devel git
distrobox-export --app code
```

OS updates and rollbacks never touch your Distrobox setups or home files.

## Add system layers with sysext

Power users can drop signed OS add-on images into `/var/lib/extensions/`. Run `systemd-sysext` to merge them over `/usr` without rebuilding the base OS.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
