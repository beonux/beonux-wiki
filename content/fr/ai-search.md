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
cur_ai: " aria-current=\"page\""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "IA locale et recherche | Beonux Wiki"
description: "Trouvez vos applis avec Super + Espace, obtenez des idées de commandes et activez un assistant local qui reste sur votre PC."
keywords: "beonux-assist, beonux-search, sqlite fts5, qwen2.5, maj tab"
translation_key: "ai-search"
headline: "Demandez et trouvez, sur votre PC"
lead: "Beonux a un assistant, mais il vous attend. Vous le téléchargez vous-même, et il ne lit vos fichiers que si vous l'autorisez."
crumb: "IA locale et recherche"
group_label: "Le fonctionnement"
toc_1: "Activer le modèle local"
toc_1_id: "activer-le-modele-local"
toc_2: "Demander avec Super + Espace"
toc_2_id: "demander-avec-super-espace"
toc_3: "Idées de commande avec Maj + Tab"
toc_3_id: "idees-de-commande-avec-maj-tab"
toc_4: "Gérer la recherche et la vie privée"
toc_4_id: "gerer-la-recherche-et-la-vie-privee"
prev_href: "/fr/architecture/"
prev_label: "Mises à jour"
next_href: "/fr/security/"
next_label: "Sécurité et SSH"
md_url: "/fr/ai-search.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/ai-search.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/quickstart/"
related_1_label: "Premiers pas"
related_2_href: "/fr/installation/"
related_2_label: "Installer Beonux"
related_3_href: "/fr/changelog/"
related_3_label: "Notes de version"
---

## Activer le modèle local

L'assistant est éteint tant que vous ne l'installez pas. Son modèle tourne sur votre ordinateur, avec `llama.cpp`.

Cette commande télécharge le modèle **Qwen2.5-1.5B-Instruct**, le vérifie avec SHA-256 et lance le service :

```bash
beonux-assist setup
systemctl --user status beonux-ai.service
```

Cliquez aussi sur **Set Up Local Offline AI** dans le menu, quand vous démarrez depuis la clé USB. Même sans modèle, `beonux-assist` répond déjà aux questions clés sur Beonux.

Le modèle tourne sous votre compte, et non comme un service du système. Il n’a aucun port réseau : les autres ordinateurs ne peuvent pas l’atteindre. Il répond par un seul fichier privé, dans un dossier que seul votre compte peut ouvrir.

Cinq minutes après votre dernière question, le modèle quitte la mémoire. La question suivante le fait revenir.

## Demander avec Super + Espace

Appuyez sur **Super + Espace** sur le bureau. Tapez le nom d'une appli pour l'ouvrir. Commencez par `?` pour poser une question à votre assistant local.

Le même `?` trouve aussi vos fichiers, si vous l'autorisez. Ouvrez System Settings, puis **Beonux AI**, et activez **Read your files**. Avant cela, aucun fichier n'est lu.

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

La recherche ne lit aucun fichier avant votre accord. Même après, elle laisse de côté les dossiers cachés, `~/.ssh`, `~/.gnupg` et les fichiers en `.key`, `.pem` ou `.kdbx`. Pour en écarter d'autres, notez leurs noms dans un fichier `.aiignore` de votre dossier personnel.
