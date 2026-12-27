# Matériel Mac et Zen 4

> Beonux tourne bien sur les Mac Intel T2 et les PC AMD Ryzen Zen 4 dès le premier boot.

## MacBook Air 2019

Personne n'a encore testé Beonux sur ce Mac. Gardez macOS et essayez la clé Live avant toute installation. Sur un MacBook Air 2019 (`MacBookAir8,2`), les étapes devraient être :

1. Ouvrez macOS Recovery (**Cmd + R**) puis **Utilitaire Sécurité au démarrage**.
2. Choisissez **Aucune sécurité** et activez le boot USB.
3. Redémarrez en tenant **Option (Alt)** puis choisissez **EFI Boot**.
4. Sélectionnez **Beonux Live (Apple Intel T2)** dans la liste.

Notre installateur repère seul les Mac T2. Il choisit `x86-64-v3` et charge `apple-bce` et `hid-apple` pour le clavier et le pavé tactile.

## AMD Ryzen Zen 4 (Geekom A9)

Sur un PC AMD Ryzen 7000, 8000 ou 9000 comme le Geekom A9, Beonux détecte AVX-512 et choisit `znver4`. Les pilotes libres `amdgpu` et Vulkan tournent tout de suite.

## Écrans Retina et 4K

L'écran de démarrage charge le logo `@2x` dès `2200×1350`. Le **b** reste net sur Mac Retina et sur écran 4K. Réglez l'échelle de chaque écran dans `~/.config/niri/config.kdl`.

## Wi-Fi avec iwd

Cliquez sur le Wi-Fi dans le Centre de contrôle (**Super + A**). Dans Kitty, utilisez aussi `iwctl` :

```bash
iwctl station wlan0 scan
iwctl station wlan0 get-networks
iwctl station wlan0 connect "MonReseau"
```
