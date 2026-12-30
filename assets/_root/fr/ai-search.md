# Demandez et trouvez, sur votre PC

> Beonux a un assistant, mais il vous attend. Vous le téléchargez vous-même, et il ne lit vos fichiers que si vous l'autorisez.

## Activer le modèle local

L'assistant est éteint tant que vous ne l'installez pas. Son modèle tourne sur votre ordinateur, avec `llama.cpp`.

Cette commande télécharge le modèle **Qwen2.5-1.5B-Instruct**, le vérifie avec SHA-256 et lance le service :

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

Cliquez aussi sur **Set Up Local Offline AI** dans le menu, quand vous démarrez depuis la clé USB. Même sans modèle, `beonux-assist` répond déjà aux questions clés sur Beonux.

Le modèle tourne sous votre compte, et non comme un service du système. Il n’a aucun port réseau : les autres ordinateurs ne peuvent pas l’atteindre. Il répond par un seul fichier privé, dans un dossier que seul votre compte peut ouvrir.

Cinq minutes après votre dernière question, le modèle quitte la mémoire. La question suivante le fait revenir.

## Demander avec Super + Espace

Appuyez sur **Super + Espace** sur le bureau. Tapez le nom d'une appli pour l'ouvrir. Commencez par `?` pour poser une question à votre assistant local.

Le même `?` trouve aussi vos fichiers, si vous l'autorisez. Ouvrez System Settings, puis **Beonux AI**, et activez **Read your files**. Avant cela, aucun fichier n'est lu.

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

La recherche ne lit aucun fichier avant votre accord. Même après, elle laisse de côté les dossiers cachés, `~/.ssh`, `~/.gnupg` et les fichiers en `.key`, `.pem` ou `.kdbx`. Pour en écarter d'autres, notez leurs noms dans un fichier `.aiignore` de votre dossier personnel.
