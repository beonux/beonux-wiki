# Compiler les sources

> Tout le code de Beonux est libre sur GitHub. Créez vos propres images disque ou ISO Live chez vous.

## Les 12 dépôts Beonux

Nous rangeons Beonux en 12 petits dépôts clairs sous `github.com/beonux` pour lire et tester vite.

| Dépôt | Rôle |
| --- | --- |
| `beonux-src` | Images OS EROFS + `dm-verity` (`mkosi`) |
| `beonux-iso` | Outil ISO Live (`buildiso.sh`) |
| `beonux-calamares` | Installateur graphique et thème Dusk |
| `beonux-settings` | Réglages noyau, Niri et outils IA |
| `beonux-plymouth` | Écran de démarrage `b` Dusk et Porcelaine |
| `beonux-upgrade` | Outil Rust de mise à jour A/B et secours |
| `beonux-shell` | Bureau Beonux Shell et plugin BeonuxAI |
| `beonux-icons` | Logo `b` pur et thèmes d'icônes |
| `beonux.github.io` | Site principal (`beonux.com`) |
| `beonux-wiki` | Ce manuel (`wiki.beonux.com`) |
| `beonux-press` | Kit presse et plan de lancement |
| `.github` | Profil et règles de l'org |

## Créer l'image disque OS

Clonez `beonux-src`, chargez le shell et les icônes, lancez les tests puis `mkosi` :

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-src.git
cd beonux-src
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Créer l'ISO Live

Installez `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools` et `grub` sur un hôte Arch ou CachyOS, puis lancez :

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Lancer les tests

Chaque dépôt propose `make test`. La cible vérifie la syntaxe, lance les tests et simule une install dans un dossier temporaire.
