# First steps & shortcuts

> Learn the core Niri scrollable-tiling gestures, switch between Dusk and Porcelain, and verify your system posture on your very first sign-in.

## What happens on first sign-in

During boot, `beonux-plymouth` hides console clutter behind the centered plain **b** mark and a hairline progress bar (press **Esc** at any time for text boot logs). After you sign in through `greetd`, `beonux-first-login` runs once offline:

- Creates `~/Applications` for portable AppImages and `~/.local/share/beonux/models` for local AI weights.
- Seeds default configs for Niri, Beonux Shell, Kitty, Starship, Mise, Fontconfig, GTK, `~/.config/beonux/ai-policy.json`, and `~/.aiignore`.
- Never overwrites any file you have already customized, and makes **zero network requests**.

## Essential keyboard shortcuts

Niri arranges windows in an infinite horizontal strip so opening a new app never crushes your existing columns.

| Shortcut | Action |
| --- | --- |
| `Super + Space` | Open Beonux Shell Spotlight launcher & BeonuxAI |
| `Super + Enter` | Open Kitty terminal (Zsh + Starship + Rust CLI tools) |
| `Super + E` | Open Yazi file manager |
| `Super + H` / `Super + L` | Focus column left / right |
| `Super + Shift + H` / `L` | Move column left / right |
| `Super + Tab` | Open Niri workspace overview |
| `Super + A` | Open Beonux Shell Control Centre |
| `Super + Q` | Close focused window |
| `Shift + Tab` (in Zsh) | Inline offline AI command suggestions (never auto-executes) |

## Switching Dusk and Porcelain

Press **Super + A** to open the Control Centre, then open **Settings → Appearance → Theme & colors**. Choose **Dusk** (`#0d0d18`) for low-light focus or **Porcelain** (`#f7f6f2`) for bright daylight. Both themes pair with matching wallpapers and `beonux-icons`.

## Verify your fresh installation

Open Kitty (`Super + Enter`) and run:

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

A healthy default system reports active A/B slot status, **zero listening network ports**, and `mlkem768x25519-sha256` first in the SSH key-exchange list.
