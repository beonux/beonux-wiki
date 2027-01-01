# Premiers pas

> Vos dix premières minutes : ouvrez une session, passez d’une fenêtre à l’autre et choisissez un thème clair ou sombre.

## Votre première session

Au démarrage, vous voyez le logo **b** et une fine barre. Appuyez sur **Échap** pour lire les messages de démarrage.

À la première connexion, Beonux crée `~/Applications` et copie les réglages de base. Il ne remplace jamais vos propres fichiers.

Cette première session se passe de réseau. S’il y en a un, Beonux y prend l’heure, les mises à jour et la liste des apps.

## Raccourcis clés du bureau

Vos fenêtres se suivent sur une longue rangée. Ouvrez-en une autre : les premières gardent leur largeur.

| Touches | Action |
| --- | --- |
| `Super + Espace` | Ouvrir une app |
| `Super + Entrée` | Ouvrir Terminal |
| `Super + Alt + E` | Ouvrir Fichiers |
| `Super + Alt + ←` ou `→` | Aller à la fenêtre de gauche ou de droite |
| `Ctrl + Super + Alt + ←` ou `→` | Déplacer la fenêtre à gauche ou à droite |
| `Super + Alt + F` | Changer la largeur de la fenêtre : un quart, la moitié, environ deux tiers, tout l’écran |
| `Super + Tab` | Voir toutes les fenêtres à la fois |
| `Super + Alt + V` | Revoir vos copies |
| `Super + Alt + I` | Lire vos notifications |
| `Super + Alt + Espace` | Ouvrir le Centre de contrôle |
| `Super + Maj + 4` | Capturer une partie de l’écran |
| `Super + Q` | Fermer la fenêtre |
| `Super + Échap` | Verrouiller l’écran |

Super est la touche Windows d’un clavier PC et la touche Commande d’un clavier Mac.

## Utiliser le terminal

Terminal s’adresse à ceux qui tapent des commandes. Au quotidien, vous n’en avez jamais besoin. Ouvrez-le avec **Super + Entrée**.

**Chaque commande forme un bloc.** Une commande et sa réponse restent ensemble. Cliquez sur un bloc ou touchez-le pour le choisir. Copiez alors le résultat, copiez la commande ou relancez-la.

**Copier et coller.** Faites glisser le pointeur sur le texte pour le sélectionner. **Super + C** le copie, **Super + V** le colle. Sur un écran tactile, laissez le doigt sur un mot, puis glissez pour en prendre d’autres.

**Rechercher.** Faites **Super + F** et tapez ce que vous cherchez. La recherche part de la ligne la plus récente et remonte. **Entrée** montre le résultat précédent, **Échap** ferme la recherche.

**Changer la taille du texte.** Faites **Ctrl** et **+** ou **−**. **Ctrl + 0** rétablit la taille habituelle.

**Ouvrir plus.** **Super + T** ouvre un onglet dans le même dossier, **Super + N** une nouvelle fenêtre. **Super + W** ferme l’onglet. Si une commande est encore en cours, Terminal demande d’abord.

**À votre goût.** Terminal lit le fichier `~/.config/beonux-terminal/settings`. Une autre taille de lettres ou un autre thème compte aussitôt.

```text
letters = 13
theme = system
```

Le thème peut être `system` (celui du bureau), `light` (clair) ou `dark` (sombre).

## Choisir Dusk ou Porcelaine

Un écran sombre le soir ? Faites **Super + Alt + Espace** pour ouvrir le Centre de contrôle. Ouvrez **Paramètres système**, puis **Apparence**, et choisissez **Dusk**. **Porcelaine** est le thème clair.

## Vérifier votre PC

Ouvrez Terminal (**Super + Entrée**) et lancez ces trois commandes :

```bash
sudo beonux-upgrade status
ss -tulnp
ssh -G example.invalid | grep '^kexalgorithms '
```

La première commande montre la version active, et la dernière commence par `mlkem768x25519-sha256`.

`ss -tulnp` montre ce qui écoute. Rien n’écoute les autres ordinateurs. Sur un système sain, chaque ligne nomme 127.0.0.53 ou 127.0.0.54. Cette partie cherche des noms pour vos propres programmes.
