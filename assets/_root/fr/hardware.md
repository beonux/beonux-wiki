# Matériel Mac et Zen 4

> Beonux n'est testé que dans des machines virtuelles pour l'instant. Cette page dit à quoi s'attendre sur un vrai Mac ou PC.

## MacBook Air 2019

Personne n'a encore testé Beonux sur ce Mac. Gardez macOS et essayez la clé Live avant toute installation. Sur un MacBook Air 2019 (`MacBookAir8,2`), les étapes devraient être :

1. Ouvrez macOS Recovery (**Cmd + R**) puis **Utilitaire Sécurité au démarrage**.
2. Choisissez **Aucune sécurité** et activez le boot USB.
3. Redémarrez en tenant **Option (Alt)** puis choisissez **EFI Boot**.
4. Sélectionnez **Beonux Live (Apple Intel T2)** dans la liste.

Les pilotes du clavier, du pavé tactile et du son des Mac T2 sont dans le système. Personne ne les a encore essayés sur un vrai Mac, et le son peut être mauvais. Gardez un clavier et une souris USB. Le Wi-Fi demande des fichiers de votre propre macOS, et aucun outil ne les copie encore.

## AMD Ryzen Zen 4 et plus récents

La version `znver4` est faite pour les PC à processeur AMD Ryzen 7000, 8000 ou 9000. Elle demande AVX-512 et contient les pilotes libres `amdgpu` et Vulkan. Aucun de ces PC n'a encore été testé avec Beonux sur son propre disque.

## Écrans Retina et 4K

L'écran de démarrage charge le logo `@2x` dès `2200×1350`. Le **b** reste net sur Mac Retina et sur écran 4K. Réglez l'échelle de chaque écran dans `~/.config/niri/config.kdl`.

## Wi-Fi avec iwd

Cliquez sur le Wi-Fi dans le Centre de contrôle (**Super + Alt + Espace**). Dans Kitty, utilisez aussi `iwctl` :

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "MonReseau"
```
