# First steps

> Your first ten minutes: sign in, move between windows and choose a light or dark look.

## Your first sign-in

At startup you see the **b** mark and a thin bar. Press **Esc** to read the startup messages instead.

When you sign in the first time, Beonux creates `~/Applications` and copies default configs for windows, shell, Kitty, and search. It never touches files you edit later. This first sign-in needs no network. When there is one, Beonux goes online for the time, updates and weather.

## Key desktop shortcuts

Your windows stand side by side in one long row. Open another and the rest keep their width.

| Keys | What it does |
| --- | --- |
| `Super + Space` | Open an app |
| `Super + Enter` | Open Kitty, the terminal |
| `Super + Alt + E` | Open Files |
| `Super + Alt + ←` or `→` | Go to the window on the left or right |
| `Ctrl + Super + Alt + ←` or `→` | Move the window left or right |
| `Super + Alt + R` | Change the width of the window |
| `Super + Alt + F` | Make the window as wide as the screen |
| `Super + Tab` | See every window at once |
| `Super + Alt + V` | See what you copied |
| `Super + Alt + I` | Read your notifications |
| `Super + Alt + Space` | Open the Control Centre |
| `Super + Shift + 4` | Take a picture of part of the screen |
| `Super + Q` | Close the window |
| `Super + Escape` | Lock the screen |
| `Shift + Tab` (in Zsh) | See command hints without running them |

Super is the Windows key on a PC keyboard and Command on a Mac keyboard.

## Switch Dusk and Porcelain

Prefer a dark screen at night? Press **Super + Alt + Space** to open the Control Centre. Open **Settings**, then **Appearance**, and pick **Dusk**. **Porcelain** is the light look.

## Run a quick health check

Press **Super + Enter** to open Kitty and run three fast checks:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A clean system shows your active boot slot, zero open ports, and `mlkem768x25519-sha256` at the front of SSH.
