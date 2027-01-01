# Apps and containers

> Get most apps from the store. For the others, use one file, or an Arch box of their own.

## Desktop apps with AppImage

For most apps, open **Bazaar**, the app store, and search by name. It installs them from Flathub.

AppImages are the other way, since Beonux keeps `/usr` read-only. Each AppImage brings its own libs and saves your data in normal XDG folders.

Both `fuse2` and `fuse3` come pre-installed. Drop any `.AppImage` file into `~/Applications`, mark it runnable, and launch it:

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR in Distrobox

Need full Arch `pacman` or AUR tools? Create an Arch box inside your home folder with Distrobox and Podman. The system around it stays as it was.

```bash
distrobox create --name dev --image docker.io/library/archlinux:latest
distrobox enter dev
```

Your terminal is now in the box. Install your tools there. The last line puts the editor Code into your launcher:

```bash
sudo pacman -Syu base-devel git code
distrobox-export --app code
```

OS updates never touch your Distrobox setups or home files.

## Apps that need X11

Beonux leaves out X11, an older display system. Steam and other apps that need it won’t open, whichever way you install them.

## Add system layers with sysext

Power users can drop signed OS add-on images into `/var/lib/extensions/`. Run `systemd-sysext` to merge them over `/usr` without rebuilding the base OS.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
