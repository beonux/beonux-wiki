# Ce que Beonux règle pour vous

> Rien ici ne demande votre attention. Si vous aimez savoir ce qui est réglé, et où, cette page le liste. Nous n'avons encore publié aucun test de vitesse.

## Une version pour votre processeur

Il n’y a qu’une image de Beonux. Elle est faite pour les processeurs avec les instructions `x86-64-v3` : Intel Core à partir de 2013, et AMD Ryzen. Le MacBook Air 2019 n’est pas encore testé.

Elle tourne sur le noyau CachyOS BORE. Son ordonnanceur est conçu pour favoriser votre app quand tous les cœurs travaillent.

## Règles du noyau

Beonux ajoute un seul fichier de règles, `/usr/lib/sysctl.d/99-beonux-hardening.conf`. Il cache les adresses du noyau, et seul un administrateur peut regarder dans une app ouverte.

Il fixe aussi `vm.max_map_count = 2147483642` pour les apps qui projettent beaucoup de fichiers en mémoire, comme l'IA locale.

## Mémoire et swap

Quand la mémoire manque, Beonux compresse les données inactives avec `zstd` et les garde en mémoire (zram). Cet espace est aussi grand que votre mémoire, jusqu'à 16 Go. Beonux règle Hugepages sur `madvise` : une app en reçoit quand elle en demande.

## Wayland et terminal

Beonux active Wayland pour Firefox, Qt, SDL et Electron. Le terminal vient avec `eza`, `bat`, `rg`, `fd` et `starship`.
