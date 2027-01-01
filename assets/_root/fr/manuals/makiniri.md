# Gestionnaire de fenêtres

> Rangez vos fenêtres et passez de l’une à l’autre.

Makiniri arranges your windows in a row, side by side. A new window opens beside the one you have, and nothing gets smaller.

In Beonux, Makiniri starts when you sign in, and there is nothing to set up. Beonux has a bar, a dock and more keys around it: read [Using the shell](https://github.com/beonux/beonux-shell/blob/main/docs/USER-MANUAL.md) instead. On a Mac, read [Makiniri on the Mac](https://github.com/beonux/beonux-makiniri/blob/7c460cb7d561915ebb34e3f25b221863628166f7/docs/MAC.md).

This page is for another Linux system. There, Makiniri comes with these few keys and nothing else on the screen. It was not tried on a computer with another system so far, only its tests ran there.

## Start it

Build and install it as the [README](https://github.com/beonux/beonux-makiniri/blob/7c460cb7d561915ebb34e3f25b221863628166f7/README.md#quick-start) shows. Then sign out, choose the session **Beonux** on the login screen, and sign in. You see an empty desktop: press **Super + Enter** for a terminal. Super is the key with the Windows sign, or Command.

Nothing you had is changed. To go back, leave with **Control + Alt + Delete** and choose your earlier session.

## The keys

| To | Press |
| :--- | :--- |
| Open a terminal | Super + Enter |
| See all windows | Super + Tab |
| Go to the window on the left, on the right, above or below | Super + Alt + an arrow |
| Move the window left or right | Super + Alt + Control + ← or → |
| Change its width | Super + Alt + R |
| Let it float over the others, or put it back | Super + Alt + Enter |
| Put it away. Super + Tab shows it again, beside the workspaces | Super + M |
| Close it | Super + Q |
| Show the desktop | Super + Alt + D |
| Go to the workspace above or below | Super + Alt + Page Up or Page Down |
| Leave | Control + Alt + Delete |

On a touchpad or a touch screen, four fingers up show all windows. Four fingers down show the desktop.

With two screens side by side, the row goes on from one to the other. `layout { row-across-screens false; }` gives each screen a row of its own.

## Choose your own keys and programs

Write `~/.config/makiniri/config.kdl`. It takes the place of the keys above. So begin with a copy of [the list that holds without a file](https://github.com/beonux/beonux-makiniri/blob/7c460cb7d561915ebb34e3f25b221863628166f7/linux/src/default.kdl). A small file looks like this:

```kdl
spawn-at-startup "waybar"

input {
    keyboard {
        xkb { layout "fr"; }
    }
}

layout { gaps 13; }

binds {
    Mod+Return { spawn "foot"; }
    Mod+Q { close-window; }
    Mod+Tab { toggle-overview; }
    Ctrl+Alt+Delete { quit; }
}
```

A change counts as soon as you save it. If the file has a mistake, the last good one stays in use. Look at it before you sign in with it:

```sh
makiniri validate
```

It names each line that does nothing here, with the reason. [What is read](https://github.com/beonux/beonux-makiniri/blob/7c460cb7d561915ebb34e3f25b221863628166f7/docs/CONFIG.md) lists every setting.

## When you come from niri

1. Leave your file where it is. Makiniri reads `~/.config/niri/config.kdl` when it finds no file of its own.
2. Ask what it makes of it: `makiniri validate -c ~/.config/niri/config.kdl`.
3. Sign in to the session **Beonux**. Your session of niri stays on the login screen, beside it.
4. To change something for Makiniri alone, copy the file to `~/.config/makiniri/config.kdl`. From then on only that one counts here.

`makiniri msg` takes the place of `niri msg`, with the same requests, and programs made for niri find it by themselves. [What differs from niri](https://github.com/beonux/beonux-makiniri/blob/7c460cb7d561915ebb34e3f25b221863628166f7/docs/COMPARISON.md) says what you gain and what you lose.

## When you come from another desktop

| You are used to | In Makiniri |
| :--- | :--- |
| GNOME or KDE: windows that lie over each other | They stand side by side. Super + Alt + Enter lets one float |
| GNOME: the overview | Super + Tab |
| GNOME or KDE: a bar, settings, a list of apps | Makiniri has none of its own. Start the ones you like with `spawn-at-startup`, or use Beonux |
| Sway or i3: a tree of splits | One row for each workspace, and a window keeps its width when another opens |
| Hyprland: workspaces with numbers | Workspaces lie above and below each other, and there is always an empty one at the end |
| Programs made only for X11 | They do not run |

## When something goes wrong

| You see | Do this |
| :--- | :--- |
| Super + Enter opens nothing | Install a terminal. Makiniri looks for `$TERMINAL`, then for beonux-terminal, kitty, foot, alacritty, ghostty, konsole, gnome-terminal and xterm |
| The keys of your file do nothing | Run `makiniri validate` in a terminal and read the line it names |
| The screen stays black | Press Control + Alt + F3, sign in, and read `journalctl --user -b -u makiniri` |
| An app cannot open a file or share the screen | Install `xdg-desktop-portal-gtk`, and `xdg-desktop-portal-wlr` for the screen |

## Take it away

In the folder where you built it, `sudo make uninstall-linux` removes the files that the installation put there, and nothing else. Your settings in `~/.config` stay. Delete `~/.config/makiniri` yourself if you no longer want them.
