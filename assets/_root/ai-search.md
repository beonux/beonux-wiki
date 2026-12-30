# Ask and find, on your own PC

> Beonux has an assistant, but it waits for you. You download it yourself, and it reads your files only if you allow it.

## Turn on the local model

The assistant is off until you set it up. Its model runs on your own computer, with `llama.cpp`.

This command downloads the **Qwen2.5-1.5B-Instruct** model, checks it with SHA-256 and starts the service:

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

You can also click **Set Up Local Offline AI** in the launcher when you start from the USB stick. Even before you download a model, `beonux-assist` answers core OS questions from its built-in guide.

The model runs under your own account, not as a system service. It has no network port, so other computers cannot reach it. It answers through one private file, in a folder only your account can open.

Five minutes after your last question, the model leaves the memory. Your next question brings it back.

## Ask with Super + Space

Press **Super + Space** anywhere on your desktop. Type the name of an app to open it. Start with `?` to ask your local assistant a question without opening a browser.

The same `?` finds your files too, once you allow it. Open System Settings, then **Beonux AI**, and turn on **Read your files**. Until then, no file is read.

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

Search reads no file until you allow it. Even then it leaves out hidden folders, `~/.ssh`, `~/.gnupg`, and files that end in `.key`, `.pem` or `.kdbx`. To leave out more, write their names in a file called `.aiignore` in your home folder.
