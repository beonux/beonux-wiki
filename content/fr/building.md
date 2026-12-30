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
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: " aria-current=\"page\""
cur_changes: ""
title: "Compiler les sources | Beonux Wiki"
description: "Compilez Beonux depuis les sources : récupérez les dépôts, créez l’image du système et l’ISO Live, puis lancez les tests chez vous."
keywords: "compiler beonux, mkosi, buildiso.sh, archiso"
translation_key: "building"
headline: "Compiler les sources"
lead: "Tout le code de Beonux est libre sur GitHub. Créez vos propres images disque ou ISO Live chez vous."
crumb: "Compiler les sources"
group_label: "Aide et code source"
toc_1: "Les dépôts Beonux"
toc_1_id: "les-depots-beonux"
toc_2: "Créer l'image disque OS"
toc_2_id: "creer-l-image-disque-os"
toc_3: "Créer l'ISO Live"
toc_3_id: "creer-l-iso-live"
toc_4: "Lancer les tests"
toc_4_id: "lancer-les-tests"
prev_href: "/fr/troubleshooting/"
prev_label: "Dépannage"
next_href: "/fr/changelog/"
next_label: "Notes de version"
md_url: "/fr/building.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/building.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/changelog/"
related_1_label: "Notes de version"
related_2_href: "/fr/architecture/"
related_2_label: "Mises à jour"
related_3_href: "/fr/quickstart/"
related_3_label: "Premiers pas"
---

## Les dépôts Beonux

Nous rangeons Beonux en petits dépôts clairs sous `github.com/beonux` pour lire et tester vite.

| Dépôt | Rôle |
| --- | --- |
| `beonux-core` | Images OS EROFS + `dm-verity` (`mkosi`) |
| `beonux-iso` | Outil ISO Live (`buildiso.sh`) |
| `beonux-calamares` | Installateur graphique et thème Dusk |
| `beonux-settings` | Paramètres système, une appli pour tous les réglages |
| `beonux-ai` | L'assistant hors ligne, éteint tant que vous ne l'activez pas |
| `beonux-plymouth` | Écran de démarrage `b` Dusk et Porcelaine |
| `beonux-upgrade` | Outil Rust de mise à jour A/B et secours |
| `beonux-recovery` | Outils de secours EFI pour le démarrage et les instantanés |
| `beonux-decisions` | Règles de mise à jour et de retour arrière, avec preuves |
| `beonux-shell` | Bureau Beonux Shell |
| `beonux-makiniri` | Le gestionnaire de fenêtres défilantes |
| `beonux-icons` | Logo `b` pur et thèmes d'icônes |
| `beonux-fonts` | Beonux Sans et les polices par langue |
| `beonux.github.io` | Site principal (`beonux.com`) |
| `beonux-wiki` | Ce manuel (`wiki.beonux.com`) |
| `beonux-press` | Kit presse et plan de lancement |
| `.github` | Profil et règles de l'org |

## Créer l'image disque OS

Clonez `beonux-core`, chargez le shell et les icônes, lancez les tests puis `mkosi` :

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-core.git
cd beonux-core
./scripts/fetch-beonux-shell.sh
./scripts/fetch-beonux-icons.sh
make test
sudo mkosi --profile x86-64-v3 build
```

## Créer l'ISO Live

Installez `archiso`, `mkinitcpio-archiso`, `git`, `squashfs-tools` et `grub` sur un hôte Arch ou CachyOS, puis lancez :

```bash
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-iso.git
cd beonux-iso
sudo ./buildiso.sh -p desktop -v -w
./testiso.sh
```

## Lancer les tests

Chaque dépôt propose `make test`. La cible vérifie la syntaxe, lance les tests et simule une install dans un dossier temporaire.
