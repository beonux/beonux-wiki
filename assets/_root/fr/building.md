# Compiler les sources

> Tout le code de Beonux est libre sur GitHub. Créez l’image du système chez vous.

## Les dépôts Beonux

Nous rangeons Beonux en petits dépôts clairs sous `github.com/beonux` pour lire et tester vite.

| Dépôt | Rôle |
| --- | --- |
| `beonux-core` | Images OS EROFS + `dm-verity` (`mkosi`) |
| `beonux-settings` | Paramètres système, une app pour tous les réglages |
| `beonux-ai` | L’assistant hors ligne, éteint tant que vous ne l’activez pas |
| `beonux-plymouth` | Écran de démarrage `b` Dusk et Porcelaine |
| `beonux-upgrade` | Outil Rust de mise à jour A/B et secours |
| `beonux-recovery` | Outils de secours EFI pour le démarrage et les instantanés |
| `beonux-decisions` | Règles pour mettre à jour et pour effacer un disque, avec preuves |
| `beonux-shell` | Bureau Beonux Shell |
| `beonux-makiniri` | Le gestionnaire de fenêtres défilantes |
| `beonux-icons` | Logo `b` pur et thèmes d’icônes |
| `beonux-fonts` | Beonux Sans et les polices par langue |
| `beonux.github.io` | Site principal (`beonux.com`) |
| `beonux-wiki` | Ce manuel (`docs.beonux.com`) |
| `beonux-press` | Kit presse |
| `.github` | Profil et règles de l’org |

## Créer l’image disque OS

Clonez `beonux-core`, chargez le shell et les icônes, lancez les tests puis `mkosi` :

```bash
git clone https://github.com/beonux/beonux-core.git
cd beonux-core
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Lancer les tests

La plupart des dépôts proposent `make check`. Cette commande lance leurs vérifications et ne change rien à votre système.
