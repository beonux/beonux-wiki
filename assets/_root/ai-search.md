# Local AI and search

> Ask questions offline, search files and apps in one place, and control what the assistant can read.

## Turn on the local model

Beonux ships `llama.cpp` wired to `127.0.0.1:11434`. It only listens on your own machine and never talks to the web.

To fetch the default **Qwen2.5-1.5B-Instruct** model with a full SHA-256 check and start the local service, run:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the Live ISO launcher. Even before you download a model, `beonux-assist` answers core OS questions from its built-in guide.

## Use Super + Space BeonuxAI

Press **Super + Space** anywhere on your desktop. Type a file name or app name to jump right to it. Start with `?` to ask your local assistant a question without opening a browser.

## Use Shift + Tab in Zsh

In Kitty, type part of a command and press **Shift + Tab**. Beonux shows safe command ideas with short notes right under your prompt.

Nothing runs until you press **Enter**. Normal **Tab** file completion still works the same way.

## Control search and privacy

One SQLite FTS5 index at `~/.local/share/beonux/search.db` serves Files, the desktop, Kitty, and your assistant. You choose which folders stay private.

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Private"
```

By default, `~/.aiignore` hides `.ssh/`, `.gnupg/`, `*.key`, `*.pem`, `*.kdbx`, and `.env` files.
