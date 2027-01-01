# Matériel Mac et Zen 4

> Beonux n’est testé que dans des machines virtuelles pour l’instant. Cette page dit à quoi s’attendre sur un vrai Mac ou PC.

## Mac Intel avec une puce T2

Personne n’a encore essayé Beonux sur un de ces Mac. Gardez macOS, et essayez Beonux depuis une clé USB avant toute installation.

Beaucoup de Mac de 2018 à 2020 ont la puce T2 d’Apple. À l’origine, elle ne démarre que macOS et Windows. Vous changez cela une seule fois :

1. Démarrez le Mac en tenant **Cmd + R**, puis entrez votre mot de passe macOS.
2. Dans la barre des menus, ouvrez **Utilitaires**, puis **Utilitaire Sécurité au démarrage**.
3. Choisissez **Aucune sécurité**, et autorisez le démarrage depuis un support externe.
4. Redémarrez, tenez **Option** et choisissez la clé USB.

**Ce que veut dire Aucune sécurité :** votre Mac ne vérifie plus ce qui démarre, macOS compris. Une personne qui a votre Mac en main pourrait y démarrer un autre système.

**Pour revenir en arrière :** ouvrez la même fenêtre, choisissez **Sécurité maximale** et interdisez les supports externes. macOS démarre comme avant, et Beonux ne démarre plus. Apple explique [chaque réglage](https://support.apple.com/fr-fr/102522).

Le Wi-Fi demande des fichiers qui sont à Apple. Un [petit script](https://github.com/beonux/beonux-core/blob/main/docs/MAC.md) les copie de votre macOS vers la clé USB : lancez-le avant d’effacer macOS. Le son peut être mauvais, et Touch ID ne marche pas. Gardez un clavier et une souris USB.

## AMD Ryzen Zen 4 et plus récents

L’unique image de Beonux est aussi faite pour les PC à processeur AMD Ryzen 7000, 8000 ou 9000. Elle contient les pilotes libres `amdgpu` et Vulkan de Mesa. Les cartes NVIDIA ne sont pas encore prises en charge. Aucun de ces PC n’a encore été testé avec Beonux sur son propre disque.

## Écrans Retina et 4K

L’écran de démarrage charge le logo `@2x` dès `2200×1350`. Le **b** reste net sur Mac Retina et sur écran 4K. Réglez l’échelle de chaque écran dans `~/.config/niri/config.kdl`.

## Wi-Fi avec iwd

Cliquez sur la tuile Wi-Fi du Centre de contrôle (**Super + Alt + Espace**) pour rejoindre un réseau. Dans Terminal, utilisez aussi `iwctl` :

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "MonReseau"
```
