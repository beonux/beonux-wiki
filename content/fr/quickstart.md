---
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
site_path: "/"
locale_path: "/fr/"
base_path: "/"
home_rel: "fr/"
en_current: ""
fr_current: " aria-current=\"true\""
site_url: "https://wiki.beonux.com/"
form_origin: "https://wiki.beonux.com"
name: "Beonux Wiki"
short_name: "Beonux Wiki"
version_label: "v0.0.1"
author: "Projet Beonux"
label_version: "Notes de version Beonux OS 0.0.1"
label_skip: "Aller au contenu"
label_menu: "Menu"
label_nav: "Navigation"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Porcelaine"
label_theme_dark: "Dusk"
label_docs: "Manuel"
label_docs_nav: "Sections du manuel Beonux"
label_footer_nav: "Manuel"
label_project: "Projet"
label_crumbs: "Fil d'Ariane"
label_pager: "Page suivante et précédente"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_updated: "Mis à jour"
label_edit: "Modifier sur GitHub"
label_report: "Signaler un bug"
label_licence: "Licence"
label_credits: "Crédits photo"
label_security: "Sécurité"
label_copy: "Copier"
label_copied: "Copié"
label_copy_page: "Copier la page"
label_copy_page_title: "Copier cette page en Markdown"
label_view_md: "Voir en Markdown"
label_related: "Pages liées"
label_ask: "Poser une question"
label_search: "Chercher dans le manuel Beonux"
search_placeholder: "Chercher dans Beonux Wiki"
find_results: "Sections"
find_answer: "Réponse du manuel Beonux"
find_answer_note: "Extrait direct du manuel. Tourne dans votre navigateur."
find_sources: "Sources"
find_none: "Aucun résultat. Essayez des mots plus simples."
find_no_answer: "Pas de réponse directe. Voir les guides proches."
find_count: "{n} sections trouvées"
find_hint: "Entrée pour ouvrir, Échap pour fermer"
find_loading: "Chargement de l'index"
nav_home: "Accueil"
nav_start: "Installer"
nav_guides: "Guides"
nav_concepts: "Fonctionnement"
nav_ref: "Aide"
nav_changes: "Versions"
grp_start: "Démarrer"
grp_guides: "Bureau et matériel"
grp_concepts: "Le fonctionnement"
grp_ref: "Aide et code source"
side_install: "Installer Beonux"
side_quickstart: "Premiers pas"
side_config: "Vitesse et réglages"
side_apps: "Apps et conteneurs"
side_hardware: "Mac et Zen 4"
side_arch: "Mises à jour"
side_ai: "IA locale et recherche"
side_security: "Sécurité et SSH"
side_trouble: "Dépannage"
side_build: "Compiler les sources"
side_changes: "Notes de version"
footer_note: "Beonux OS allie vitesse CachyOS, mises à jour A/B sûres, fenêtres défilantes et IA locale."
copyright: "Code sous licence MIT ou Apache-2.0."
screenshot_alt: "Écran de démarrage et bureau Beonux OS."
issues_href: "https://github.com/beonux/beonux-wiki/issues"
licence_href: "https://github.com/beonux/beonux-wiki/blob/main/LICENSE"
security_href: "https://github.com/beonux/beonux-wiki/blob/main/SECURITY.md"
date: "2026-12-20"
date_label: "20 décembre 2026"
slug_install: "installation"
slug_quickstart: "quickstart"
slug_config: "configuration"
slug_apps: "apps"
slug_hardware: "hardware"
slug_arch: "architecture"
slug_ai: "ai-search"
slug_security: "security"
slug_trouble: "troubleshooting"
slug_build: "building"
slug_changes: "changelog"
cur_install: ""
cur_quickstart: " aria-current=\"page\""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Premiers pas | Beonux Wiki"
description: "Ouvrez votre première session, apprenez les raccourcis, passez du clair au sombre et vérifiez que votre système va bien."
keywords: "raccourcis beonux, fenêtres défilantes, dusk porcelaine"
translation_key: "quickstart"
headline: "Premiers pas"
lead: "Vos dix premières minutes : ouvrez une session, passez d'une fenêtre à l'autre et choisissez un thème clair ou sombre."
crumb: "Premiers pas"
group_label: "Démarrer"
toc_1: "Votre première session"
toc_1_id: "votre-premiere-session"
toc_2: "Raccourcis clés du bureau"
toc_2_id: "raccourcis-cles-du-bureau"
toc_3: "Choisir Dusk ou Porcelaine"
toc_3_id: "choisir-dusk-ou-porcelaine"
toc_4: "Vérifier votre PC"
toc_4_id: "verifier-votre-pc"
prev_href: "/fr/installation/"
prev_label: "Installer Beonux"
next_href: "/fr/configuration/"
next_label: "Vitesse et réglages"
md_url: "/fr/quickstart.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/quickstart.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/troubleshooting/"
related_1_label: "Dépannage"
related_2_href: "/fr/hardware/"
related_2_label: "Mac et Zen 4"
related_3_href: "/fr/ai-search/"
related_3_label: "IA locale et recherche"
---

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
