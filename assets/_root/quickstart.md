# First steps

> Sign in to a ready Niri desktop, learn nine quick shortcuts, and pick Dusk or Porcelain.

## Your first sign-in

At startup, Beonux shows a clean centered **b** mark with a slim bar. Press **Esc** any time to watch the boot text log instead.

When you sign in the first time, Beonux creates `~/Applications` and copies default configs for Niri, Shell, Kitty, and search. It never touches files you edit later. It also makes zero web calls at login.

## Key desktop shortcuts

Niri lines up your windows in a smooth strip from left to right. New windows open beside old ones, so nothing shrinks.

| Keys | What it does |
| --- | --- |
| `Super + Space` | Open search, app launcher, and BeonuxAI |
| `Super + Enter` | Open Kitty terminal |
| `Super + E` | Open Yazi files |
| `Super + H` / `L` | Move focus left or right |
| `Super + Shift + H` / `L` | Move the window left or right |
| `Super + Tab` | Show all open spaces |
| `Super + A` | Open the Control Centre |
| `Super + Q` | Close the current window |
| `Shift + Tab` (in Zsh) | Show command hints without running them |

## Switch Dusk and Porcelain

Press **Super + A** to open the Control Centre. Open **Settings**, then **Appearance**, then pick **Dusk** for dark rooms or **Porcelain** for daylight. Both modes swap wall art and icons right away.

## Run a quick health check

Press **Super + Enter** to open Kitty and run three fast checks:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A clean system shows your active boot slot, zero open ports, and `mlkem768x25519-sha256` at the front of SSH.
