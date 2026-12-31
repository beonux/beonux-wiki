# Fonds d’écran

> Choisissez l’une des six images, chacune en clair et en sombre.

There are six pictures: Balloon, Peak, Peacock, Golden light, Boat and Jetty. Each has a dark and a light side.

## Choose one in Beonux

They come with Beonux, so there is nothing to install.

1. Open **System Settings**, then **Wallpaper**.
2. Under **Beonux pictures**, click the one you like. Both sides are set at once.
3. To see both sides, open **Appearance**. Under **Light or dark**, choose **Light by day, dark at night**.

## Install them on another Linux

You need Git and Make. The download is about 250 MB, because it also holds the large originals.

```sh
git clone https://github.com/beonux/beonux-wallpapers.git
cd beonux-wallpapers
make install PREFIX="$HOME/.local"
```

The pictures are now in `~/.local/share/beonux/wallpapers`. Your file manager may hide the folder `.local`: press Ctrl+H to see it. Choose a picture in the settings of your desktop.

For everybody on the computer, run `sudo make install`. The pictures then go to `/usr/share/beonux/wallpapers`. On Arch Linux, `makepkg -si` does the same as a package.

## Find the right file

A file is called after its picture and its side, such as `boat-dark.jpg` and `boat-light.jpg`.

| Picture | Files begin with |
| :--- | :--- |
| Balloon | `balloon` |
| Peak | `peak` |
| Peacock | `peacock` |
| Golden light | `gold` |
| Boat | `boat` |
| Jetty | `jetty` |

Every file has 6016 by 3384 pixels.

## Remove them

First choose another picture for your desktop. Then go back to the folder `beonux-wallpapers` and run:

```sh
for picture in jpeg/*.jpg; do rm "$HOME/.local/share/beonux/wallpapers/${picture#jpeg/}"; done
rm -r "$HOME/.local/share/licenses/beonux-wallpapers"
```

If you installed them for everybody, put `sudo` before `rm` and `/usr` in place of `$HOME/.local`. Do not delete the whole folder in `/usr`: on Beonux it also holds pictures of the system.

On Arch Linux, `sudo pacman -R beonux-wallpapers` removes the package.

## Use a picture elsewhere

You may copy, change and sell the pictures. You need not ask, and you need not name us. The [credits](https://github.com/beonux/beonux-wallpapers/blob/c6e6816701059fdff64cc41f5b4ea1aaf7abd657/CREDITS.md) name the photographers all the same.

## When something is wrong

| What you see | What helps |
| :--- | :--- |
| The picture is cut at the edges | Your screen has another shape. In Beonux, open **Wallpaper** and choose **Show all of it** under **Picture shape** |
| The desktop does not offer the pictures | Not every desktop looks into that folder. Add the file by hand |
| Text on the desktop is hard to read | Light Balloon and light Peak have dark areas. Take their dark side, or another picture |

Anything else: [report it](https://github.com/beonux/beonux-wallpapers/issues).
