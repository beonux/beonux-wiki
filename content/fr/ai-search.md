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
nav_concepts: "Cœur"
nav_ref: "Aide"
nav_changes: "Versions"
grp_start: "Démarrer"
grp_guides: "Bureau et matériel"
grp_concepts: "Cœur et IA locale"
grp_ref: "Aide et code source"
side_install: "Installer Beonux"
side_quickstart: "Premiers pas"
side_config: "Vitesse et réglages"
side_apps: "Apps et conteneurs"
side_hardware: "Mac et Zen 4"
side_arch: "Mises à jour A/B"
side_ai: "IA locale et recherche"
side_security: "Sécurité et SSH"
side_trouble: "Dépannage"
side_build: "Compiler les sources"
side_changes: "Notes de version"
footer_note: "Beonux OS allie vitesse CachyOS, mises à jour A/B sûres, Niri et IA locale."
copyright: "© 2026 Sebastien Rousseau et contributeurs Beonux. Licence MIT."
screenshot_alt: "Écran de démarrage et bureau Beonux OS."
issues_href: "https://github.com/beonux/beonux-wiki/issues"
licence_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/LICENSE"
security_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/SECURITY.md"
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
cur_ai: " aria-current=\"page\""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "IA locale et recherche | Beonux Wiki"
description: "Assistant hors ligne, recherche SQLite FTS5, Maj + Tab dans Zsh et modèle Qwen2.5-1.5B vérifié."
keywords: "beonux-assist, beonux-search, sqlite fts5, qwen2.5, maj tab"
translation_key: "ai-search"
headline: "IA locale et recherche"
lead: "Posez vos questions hors ligne, cherchez partout vite et gardez la main sur vos fichiers privés."
crumb: "IA locale et recherche"
group_label: "Cœur et IA locale"
toc_1: "Activer le modèle local"
toc_1_id: "activer-le-modele-local"
toc_2: "Ouvrir BeonuxAI avec Super + Espace"
toc_2_id: "ouvrir-beonuxai-avec-super-espace"
toc_3: "Idées de commande avec Maj + Tab"
toc_3_id: "idees-de-commande-avec-maj-tab"
toc_4: "Gérer la recherche et la vie privée"
toc_4_id: "gerer-la-recherche-et-la-vie-privee"
prev_href: "/fr/architecture/"
prev_label: "Mises à jour A/B"
next_href: "/fr/security/"
next_label: "Sécurité et SSH"
md_url: "/fr/ai-search.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/fr/ai-search.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/quickstart/"
related_1_label: "Premiers pas"
related_2_href: "/fr/changelog/"
related_2_label: "Notes de version"
related_3_href: "/fr/installation/"
related_3_label: "Installer Beonux"
---

## Activer le modèle local

Beonux inclut `llama.cpp` réglé sur `127.0.0.1:11434`. Le service écoute uniquement votre PC et n'envoie rien sur le web.

Pour télécharger **Qwen2.5-1.5B-Instruct** avec contrôle SHA-256 et lancer le service local, tapez :

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

Cliquez aussi sur **Set Up Local Offline AI** dans le menu de l'ISO Live. Même sans modèle, `beonux-assist` répond déjà aux questions clés sur Beonux.

## Ouvrir BeonuxAI avec Super + Espace

Appuyez sur **Super + Espace** sur le bureau. Tapez un nom d'app ou de fichier pour l'ouvrir vite. Commencez par `?` pour poser une question à votre assistant local.

## Idées de commande avec Maj + Tab

Dans Kitty, tapez le début d'une commande puis faites **Maj + Tab**. Beonux affiche des idées sûres avec une courte note sous votre ligne.

Rien ne tourne tant que vous ne tapez pas **Entrée**. La touche **Tab** garde son rôle normal.

## Gérer la recherche et la vie privée

Un seul index SQLite FTS5 (`~/.local/share/beonux/search.db`) sert aux fichiers, au bureau, au terminal et à l'assistant. Vous décidez ce qui reste privé.

```bash
beonux-search "dm-verity" --reindex
beonux-assist policy
beonux-assist policy --allow-read false
beonux-assist policy --exclude "~/Prive"
```

Par défaut, `~/.aiignore` cache `.ssh/`, `.gnupg/`, `*.key`, `*.pem`, `*.kdbx` et `.env`.
