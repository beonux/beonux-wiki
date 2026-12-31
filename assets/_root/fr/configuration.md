# Ce que Beonux règle pour vous

> Rien ici ne demande votre attention. Si vous aimez savoir ce qui est réglé, et où, cette page le liste. Nous n'avons encore publié aucun test de vitesse.

## Deux paliers CPU clairs

Beonux compile un seul bureau pour deux familles de puces. Chaque version utilise ce que sa famille de puces sait faire.

| Palier | Pour qui | Fonctions clés |
| --- | --- | --- |
| `x86-64-v3` | PC Intel et AMD courants. MacBook Air 2019 pas encore testé | AVX2, FMA, BMI2 |
| `znver4` | AMD Ryzen 7000/8000/9000 | AVX-512, Zen 4 |

Les deux versions tournent sur le noyau CachyOS BORE. Son ordonnanceur est conçu pour favoriser votre app quand tous les cœurs travaillent.

## Règles du noyau

Beonux ajoute un seul fichier de règles, `/usr/lib/sysctl.d/99-beonux-hardening.conf`. Il cache les adresses du noyau, et seul un administrateur peut regarder dans une app ouverte.

Il fixe aussi `vm.max_map_count = 2147483642` pour les apps qui projettent beaucoup de fichiers en mémoire, comme l'IA locale.

## Mémoire et swap

Quand la mémoire manque, Beonux compresse les données inactives avec `zstd` et les garde en mémoire (zram). Cet espace est aussi grand que votre mémoire, jusqu'à 16 Go. Beonux règle Hugepages sur `madvise` : une app en reçoit quand elle en demande.

## Wayland et terminal

Beonux active Wayland pour Firefox, Qt, SDL et Electron. Le terminal vient avec `eza`, `bat`, `rg`, `fd` et `starship`.
