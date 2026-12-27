# Vitesse et réglages

> Beonux règle votre noyau, vos disques et votre RAM pour un bureau vif dès le premier jour.

## Deux paliers CPU clairs

Beonux compile un seul bureau pour deux familles de puces. Cela réduit le poids des builds et garde votre puce rapide.

| Palier | Pour qui | Fonctions clés |
| --- | --- | --- |
| `x86-64-v3` | PC Intel et AMD courants. MacBook Air 2019 pas encore testé | AVX2, FMA, BMI2 |
| `znver4` | AMD Ryzen 7000/8000/9000 et Geekom A9 | AVX-512, Zen 4 |

Les deux versions tournent sur le noyau CachyOS BORE. Votre souris reste fluide même quand tous les cœurs travaillent fort.

## Noyau et réseau rapides

Beonux sépare les règles noyau dans deux fichiers clairs sous `/usr/lib/sysctl.d/`. Ils ne se gênent jamais.

Le fichier vitesse active `cake` et `bbr` pour un web fluide. Il monte aussi les limites de fichiers pour les gros dépôts de code. Le fichier sûreté fixe `vm.max_map_count = 2147483642` pour les jeux et l'IA locale.

## Disques et swap zram

Des règles udev choisissent la bonne file pour chaque disque au boot :

- Les SSD NVMe utilisent `none`.
- Les SSD SATA utilisent `mq-deadline`.
- Les disques durs utilisent `bfq`.

Beonux active un swap zram `zstd` jusqu'à 16 Go. Il règle Hugepages sur `madvise` pour charger vite vos modèles IA. Les logs restent limités à 100 Mo.

## Wayland et audio net

Beonux active Wayland pour Firefox, Qt, SDL et Electron. Les droits audio donnent à PipeWire une priorité temps réel propre. Les shells chargent `eza`, `bat`, `rg`, `fd` et `starship`.
