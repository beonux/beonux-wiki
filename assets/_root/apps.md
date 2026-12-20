# Apps, AppImage & Distrobox

> Install desktop apps cleanly with AppImage, run full Arch pacman and AUR toolchains in Distrobox, layer optional extensions with systemd-sysext, and orchestrate coding agents with Claude Squad.

## Desktop apps: AppImage-first

Because `/usr` is read-only EROFS + `dm-verity`, Beonux adopts an **AppImage-first** model for desktop applications:

- Zero Flatpak runtime lock-in or portal friction.
- Native XDG directories (`~/.config`, `~/.local/share`) work directly.
- Both `fuse2` and `fuse3` are pre-installed, and `~/Applications` is provisioned automatically on first login.

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman and AUR via Distrobox

Need full Arch `pacman`, `paru`, or AUR build toolchains without mutating the verified host OS? Create a persistent container in your home directory using **Distrobox** and **Podman**:

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev

# Inside the container, pacman and AUR helpers work normally:
sudo pacman -Syu base-devel git
distrobox-export --app code
```

Your `$HOME` is shared seamlessly, and upgrading or rolling back Beonux OS never wipes your Distrobox containers.

## System extensions (`systemd-sysext`)

Optional signed OS extensions (such as virtualization stacks, gaming extras, or specialized toolchains) can be placed in `/var/lib/extensions/` and merged cleanly over `/usr` without rebuilding the base image or breaking A/B slot sync:

```bash
systemd-sysext status
sudo systemd-sysext refresh
```

## Multi-agent terminal workflows (Claude Squad)

Beonux bundles **Claude Squad** (`claude-squad`) alongside `tmux` and `git` so developers can orchestrate multiple interactive AI coding CLIs in parallel right from Kitty:

- Every worker task gets its own isolated `git worktree`, branch, and `tmux` session.
- Pre-configured environment variables (`95-beonux-ai-env.sh`) point `OPENAI_API_BASE` and `BEONUX_AI_ENDPOINT` at your local offline `127.0.0.1:11434/v1` server by default.
- Works with Claude Code, Codex, Gemini CLI, Aider, or local OpenAI-compatible CLIs via `-p`:

```bash
claude-squad
claude-squad -p "aider --model openai/local"
```
