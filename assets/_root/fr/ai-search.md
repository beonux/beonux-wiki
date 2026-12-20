# IA locale et recherche

> Posez vos questions hors ligne, cherchez partout vite et gardez la main sur vos fichiers privés.

## Activer le modèle local

Beonux inclut `llama.cpp` réglé sur `127.0.0.1:11434`. Le service écoute uniquement votre PC et n'envoie rien sur le web.

Pour télécharger **Qwen2.5-1.5B-Instruct** avec contrôle SHA-256 et lancer le service local, tapez :

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

Cliquez aussi sur **Set Up Local Offline AI** dans le menu de l'ISO Live. Même sans modèle, `beonux-assist` répond déjà aux questions clés sur Beonux.

## Ouvrir BeonuxAI avec Super + Espace

Appuyez sur **Super + Espace** sur le bureau. Tapez un nom d'app ou de fichier pour l'ouvrir vite. Commencez par `?` pour poser une question à votre assistant local.

## Idées de commande avec Maj + Tab

Dans Kitty, tapez le début d'une commande puis faites **Maj + Tab**. Beonux affiche des idées sûres avec une courte note sous votre ligne.

Rien ne tourne tant que vous ne tapez pas **Entrée**. La touche **Tab** garde son rôle normal.

## Gérer la recherche et la vie privée

Un seul index SQLite FTS5 (`~/.local/share/beonux/search.db`) sert aux fichiers, au bureau, au terminal et à l'assistant. Vous décidez ce qui reste privé.

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Prive"
```

Par défaut, `~/.aiignore` cache `.ssh/`, `.gnupg/`, `*.key`, `*.pem`, `*.kdbx` et `.env`.
