# Notes de version

> Découvrez ce que contiendra Beonux OS 0.0.1. Il n'est pas encore sorti.

## Nouveautés de la 0.0.1

Beonux OS 0.0.1 n'est pas encore sorti. Voici ce qu'il contiendra :

- **Cœur A/B sûr :** `/usr` en lecture seule EROFS + `dm-verity`, un volume Btrfs pour vos fichiers, outil Rust `beonux-upgrade`.
- **ISO Live et installateur :** Session Wayland Live avec noyaux BORE et LTS, une entrée de démarrage pour les Mac T2 (pas encore testée), une version Zen 4 et un installateur guidé.
- **Bureau calme :** Notre propre gestionnaire de fenêtres défilantes, Beonux Shell Dusk et Porcelaine, boot splash `b` HiDPI, réglages sysctl, udev et zram.
- **Apps et IA locale :** AppImages dans `~/Applications`, Distrobox pour AUR, recherche FTS5, `Maj + Tab` et `Qwen2.5-1.5B`.
- **Sécurité active :** Zéro port ouvert, pare-feu `nftables`, SSH post-quantique, heure signée NTS et compte root bloqué.

## Règle de version

Chaque dépôt Beonux part de `0.0.1` et monte de `0.0.1` (`0.0.999` passe à `0.1.0`). Chaque PR `feat/v<next>` passe tous les tests avant fusion.
