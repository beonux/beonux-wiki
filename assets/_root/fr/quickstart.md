# Premiers pas

> Vos dix premières minutes : ouvrez une session, passez d'une fenêtre à l'autre et choisissez un thème clair ou sombre.

## Votre première session

Au démarrage, vous voyez le logo **b** et une fine barre. Appuyez sur **Échap** pour lire les messages de démarrage.

Lors du premier login, Beonux crée `~/Applications` et copie les réglages de base. Il ne remplace jamais vos propres fichiers. Cette première session se passe de réseau. S'il y en a un, Beonux va en ligne pour l'heure, les mises à jour et la météo.

## Raccourcis clés du bureau

Vos fenêtres se suivent sur une longue rangée. Ouvrez-en une autre : les premières gardent leur largeur.

| Touches | Action |
| --- | --- |
| `Super + Espace` | Ouvrir une appli |
| `Super + Entrée` | Ouvrir Kitty, le terminal |
| `Super + Alt + E` | Ouvrir Fichiers |
| `Super + Alt + ←` ou `→` | Aller à la fenêtre de gauche ou de droite |
| `Ctrl + Super + Alt + ←` ou `→` | Déplacer la fenêtre à gauche ou à droite |
| `Super + Alt + R` | Changer la largeur de la fenêtre |
| `Super + Alt + F` | Donner toute la largeur à la fenêtre |
| `Super + Tab` | Voir toutes les fenêtres à la fois |
| `Super + Alt + V` | Revoir vos copies |
| `Super + Alt + I` | Lire vos notifications |
| `Super + Alt + Espace` | Ouvrir le Centre de contrôle |
| `Super + Maj + 4` | Capturer une partie de l'écran |
| `Super + Q` | Fermer la fenêtre |
| `Super + Échap` | Verrouiller l'écran |
| `Maj + Tab` (Zsh) | Voir des idées de commande sans les lancer |

Super est la touche Windows d'un clavier PC et la touche Commande d'un clavier Mac.

## Choisir Dusk ou Porcelaine

Un écran sombre le soir ? Faites **Super + Alt + Espace** pour ouvrir le Centre de contrôle. Ouvrez **Réglages**, puis **Apparence**, et choisissez **Dusk**. **Porcelaine** est le thème clair.

## Vérifier votre PC

Ouvrez Kitty (**Super + Entrée**) et lancez ces trois commandes :

```bash
beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

Un PC sain affiche le slot actif, zéro port ouvert et `mlkem768x25519-sha256` en tête de SSH.
