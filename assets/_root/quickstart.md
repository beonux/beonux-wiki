# First steps

> Your first ten minutes: sign in, move between windows and choose a light or dark look.

## Your first sign-in

At startup you see the **b** mark and a thin bar. Press **Esc** to read the startup messages instead.

When you sign in the first time, Beonux creates `~/Applications` and copies the basic settings. It never touches files you edit later.

This first sign-in needs no network. When there is one, Beonux goes online for the time, updates and the list of apps.

## Key desktop shortcuts

Your windows stand side by side in one long row. Open another and the rest keep their width.

| Keys | What it does |
| --- | --- |
| `Super + Space` | Open an app |
| `Super + Enter` | Open Terminal |
| `Super + Alt + E` | Open Files |
| `Super + Alt + ←` or `→` | Go to the window on the left or right |
| `Ctrl + Super + Alt + ←` or `→` | Move the window left or right |
| `Super + Alt + F` | Change the width of the window: a quarter, a half, about two thirds, the whole screen |
| `Super + Tab` | See every window at once |
| `Super + Alt + V` | See what you copied |
| `Super + Alt + I` | Read your notifications |
| `Super + Alt + Space` | Open the Control Centre |
| `Super + Shift + 4` | Take a picture of part of the screen |
| `Super + Q` | Close the window |
| `Super + Escape` | Lock the screen |

Super is the Windows key on a PC keyboard and Command on a Mac keyboard.

## Use the terminal

Terminal is for people who type commands. You never need it for everyday things. Press **Super + Enter** to open it.

**Each command is a block.** A command and its answer stay together. Click or tap a block to choose it. Then copy its answer, copy the command, or run it again.

**Copy and paste.** Drag over the text to mark it. Press **Super + C** to copy and **Super + V** to paste. On a touch screen, rest a finger on a word, then move on to take more words.

**Find something.** Press **Super + F** and type what you look for. The search starts at the newest line and goes up. **Enter** shows the match before, and **Escape** closes the search.

**Change the size of the text.** Press **Ctrl** and **+** or **−**. **Ctrl + 0** brings the usual size back.

**Open more.** **Super + T** opens a tab in the same folder, and **Super + N** a new window. **Super + W** closes the tab. If a command still runs, Terminal asks first.

**Make it yours.** Terminal reads the file `~/.config/beonux-terminal/settings`. A new size of letters or a new theme counts at once.

```text
letters = 13
theme = system
```

The theme can be `system`, `light` or `dark`.

## Switch Dusk and Porcelain

Prefer a dark screen at night? Press **Super + Alt + Space** to open the Control Centre. Open **Settings**, then **Appearance**, and pick **Dusk**. **Porcelain** is the light look.

## Run a quick health check

Press **Super + Enter** to open Terminal and run three fast checks:

```bash
sudo beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

The first line shows the version that runs, and the last one begins with `mlkem768x25519-sha256`.

`ss -tulnp` shows what listens. Nothing listens to other computers. On a healthy system, every line names 127.0.0.53 or 127.0.0.54. That part looks up names for your own programs.
