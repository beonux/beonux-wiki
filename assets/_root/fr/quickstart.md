# Premiers pas

> Ouvrez votre bureau Niri, mémorisez neuf touches clés et passez de Dusk à Porcelaine.

## Votre première session

Au démarrage, Beonux affiche le logo **b** au centre avec une fine barre. Appuyez sur **Échap** pour voir les lignes texte du noyau.

Lors du premier login, Beonux crée `~/Applications` et copie les réglages de base. Il ne remplace jamais vos propres fichiers. Il ne lance aucun appel réseau au login.

## Raccourcis clés du bureau

Niri place vos fenêtres sur une bande fluide de gauche à droite. Chaque nouvelle app garde sa place sans tasser les autres.

| Touches | Action |
| --- | --- |
| `Super + Espace` | Ouvrir la recherche et BeonuxAI |
| `Super + Entrée` | Ouvrir le terminal Kitty |
| `Super + E` | Ouvrir les fichiers Yazi |
| `Super + H` / `L` | Aller à gauche ou à droite |
| `Super + Maj + H` / `L` | Déplacer la fenêtre |
| `Super + Tab` | Voir tous les espaces |
| `Super + A` | Ouvrir le Centre de contrôle |
| `Super + Q` | Fermer la fenêtre active |
| `Maj + Tab` (Zsh) | Voir des idées de commande sans lancer |

## Choisir Dusk ou Porcelaine

Faites **Super + A** pour ouvrir le Centre de contrôle. Ouvrez **Réglages**, puis **Apparence**, et choisissez **Dusk** la nuit ou **Porcelaine** le jour. Le fond d'écran et les icônes changent tout de suite.

## Vérifier votre PC

Ouvrez Kitty (**Super + Entrée**) et lancez ces trois commandes :

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

Un PC sain affiche le slot actif, zéro port ouvert et `mlkem768x25519-sha256` en tête de SSH.
