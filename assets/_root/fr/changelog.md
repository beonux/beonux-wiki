# Notes de version

> Découvrez le contenu de Beonux OS 0.0.1 sur nos 12 dépôts.

## Nouveautés de la 0.0.1

Beonux OS 0.0.1 sort ensemble sur les 12 dépôts :

- **Cœur A/B sûr :** `/usr` en lecture seule EROFS + `dm-verity`, Btrfs `/home` et `@ai_models`, outil Rust `beonux-upgrade`.
- **ISO Live et installateur :** Session Wayland Live avec noyaux BORE et LTS, support Apple T2 et Zen 4, Calamares Dusk.
- **Bureau calme :** Niri, Beonux Shell Dusk et Porcelaine, boot splash `b` HiDPI, réglages sysctl, udev et zram.
- **Apps et IA locale :** AppImages dans `~/Applications`, Distrobox pour AUR, Claude Squad, recherche FTS5, `Maj + Tab` et `Qwen2.5-1.5B`.
- **Sécurité active :** Zéro port ouvert, pare-feu `nftables`, SSH post-quantique, heure signée NTS et compte root bloqué.

## Règle de version

Chaque dépôt Beonux part de `0.0.1` et monte de `0.0.1` (`0.0.999` passe à `0.1.0`). Chaque PR `feat/v<next>` passe tous les tests avant fusion.
