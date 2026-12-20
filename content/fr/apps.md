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
cur_apps: " aria-current=\"page\""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Apps et conteneurs | Beonux Wiki"
description: "AppImages dans ~/Applications, pacman et AUR dans Distrobox, sysext et Claude Squad."
keywords: "appimage, distrobox, aur, sysext, claude-squad"
translation_key: "apps"
headline: "Apps et conteneurs"
lead: "Lancez vos apps en AppImage, utilisez AUR dans Distrobox et pilotez vos agents code dans Kitty."
crumb: "Apps et conteneurs"
group_label: "Bureau et matériel"
toc_1: "Apps bureau en AppImage"
toc_1_id: "apps-bureau-en-appimage"
toc_2: "Pacman et AUR via Distrobox"
toc_2_id: "pacman-et-aur-via-distrobox"
toc_3: "Couches système sysext"
toc_3_id: "couches-systeme-sysext"
toc_4: "Agents code avec Claude Squad"
toc_4_id: "agents-code-avec-claude-squad"
prev_href: "/fr/configuration/"
prev_label: "Vitesse et réglages"
next_href: "/fr/hardware/"
next_label: "Mac et Zen 4"
md_url: "/fr/apps.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/fr/apps.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/architecture/"
related_1_label: "Mises à jour A/B"
related_2_href: "/fr/changelog/"
related_2_label: "Notes de version"
related_3_href: "/fr/building/"
related_3_label: "Compiler les sources"
---

## Apps bureau en AppImage

Beonux garde `/usr` en lecture seule. Le format AppImage garde vos apps simples et portables. Chaque fichier sauve ses réglages dans vos dossiers XDG normaux.

Beonux inclut `fuse2` et `fuse3`. Posez votre `.AppImage` dans `~/Applications`, rendez-le exécutable et lancez-le :

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman et AUR via Distrobox

Besoin de `pacman` ou d'outils AUR ? Créez un conteneur Arch dans votre dossier perso avec Distrobox et Podman. Le système hôte reste intact.

```bash
distrobox create --name dev --image archlinux:latest
distrobox enter dev
sudo pacman -Syu base-devel git
distrobox-export --app code
```

Les mises à jour Beonux ne touchent jamais vos conteneurs ni vos fichiers perso.

## Couches système sysext

Posez des images d'extension signées dans `/var/lib/extensions/`. Lancez `systemd-sysext` pour les lier sur `/usr` sans casser les slots A/B.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```

## Agents code avec Claude Squad

Beonux inclut `claude-squad`, `tmux` et `git`. Vous pouvez gérer plusieurs agents de code en même temps depuis un seul écran.

Chaque tâche reçoit sa branche Git, son dossier (`git worktree`) et sa session `tmux`. Par défaut, les variables IA pointent vers `127.0.0.1:11434/v1`.

```bash
claude-squad
claude-squad -p "aider --model openai/local"
```
