# Offline AI & system search

> Ask for help on your own machine with zero cloud telemetry, share one SQLite FTS5 search index across desktop and terminal, and control exactly what the assistant can read.

## Enabling the local LLM

Beonux ships `llama.cpp` (`llama-server`) and the `beonux-ai.service` user unit pre-wired to listen **strictly on `127.0.0.1:11434`** (never exposed to the network).

To download the default **Qwen2.5-1.5B-Instruct (Q4_K_M)** model on demand with full SHA-256 verification (`6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`) and start `beonux-ai.service`:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the Live ISO or installed application launcher (`beonux-ai-setup.desktop`). Even without a GGUF model downloaded, `beonux-assist` answers core Beonux OS questions instantly from its built-in offline knowledge base.

## Super+Space BeonuxAI launcher

Press **Super + Space** to open the Beonux Shell Spotlight-style launcher:

- Type an app name or filename for instant results from `beonux-search`.
- Prefix a query with `?` (or select **BeonuxAI**) to ask your local offline assistant without opening a browser.

## Shift+Tab terminal suggestions

In any Zsh session (configured via `/etc/zsh/beonux-shift-tab.zsh`):

1. Type a partial command (for example `distrobox` or `beonux-upgrade`).
2. Press **Shift + Tab**.
3. Inline command suggestions appear below your prompt, each with a concise explanation.
4. **Nothing executes until you press Enter**, and standard **Tab** completion stays untouched.

## Shared SQLite FTS5 search & privacy

`beonux-search` maintains one fast SQLite FTS5 index at `~/.local/share/beonux/search.db` shared by Files, Beonux Shell, Kitty, and `beonux-assist`:

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Private"
```

Sensitive paths (`.ssh/`, `.gnupg/`, `.config/beonux/secrets/`, `*.key`, `*.pem`, `*.kdbx`, `.env`) are excluded by default via `~/.aiignore` and `~/.config/beonux/ai-policy.json`.
