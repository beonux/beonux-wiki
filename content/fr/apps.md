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
site_url: "https://docs.beonux.com/"
form_origin: "https://docs.beonux.com"
name: "Beonux Wiki"
short_name: "Beonux Wiki"
version_label: "v0.0.1"
author: "Projet Beonux"
label_version: "Notes de version Beonux 0.0.1"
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
label_crumbs: "Fil d’Ariane"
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
find_close: "Fermer"
find_loading: "Chargement de l’index"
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
side_hardware: "PC et Mac"
side_manuals: "Modes d’emploi"
side_arch: "Mises à jour"
side_ai: "IA locale et recherche"
side_security: "Sécurité et SSH"
side_trouble: "Dépannage"
side_build: "Compiler les sources"
side_changes: "Notes de version"
footer_note: "Beonux allie vitesse CachyOS, mises à jour A/B sûres, fenêtres défilantes et IA locale."
copyright: "Code sous licence MIT ou Apache-2.0."
screenshot_alt: "Un ordinateur portable et un grand écran côte à côte, tous deux sous Beonux"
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
slug_manuals: "manuals"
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
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Apps et conteneurs | Beonux Wiki"
description: "Installez des apps avec Bazaar, lancez des AppImages, utilisez pacman et l’AUR dans Distrobox, et voyez quelles apps ne s’ouvrent pas."
keywords: "appimage, distrobox, aur, sysext"
translation_key: "apps"
headline: "Apps et conteneurs"
lead: "Prenez la plupart des apps dans la boutique. Pour les autres, un seul fichier, ou un espace Arch à part."
crumb: "Apps et conteneurs"
group_label: "Bureau et matériel"
toc_1: "Apps bureau en AppImage"
toc_1_id: "apps-bureau-en-appimage"
toc_2: "Pacman et AUR via Distrobox"
toc_2_id: "pacman-et-aur-via-distrobox"
toc_3: "Les apps qui ont besoin de X11"
toc_3_id: "les-apps-qui-ont-besoin-de-x11"
toc_4: "Couches système sysext"
toc_4_id: "couches-systeme-sysext"
prev_href: "/fr/configuration/"
prev_label: "Vitesse et réglages"
next_href: "/fr/hardware/"
next_label: "PC et Mac"
md_url: "/fr/apps.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/apps.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/architecture/"
related_1_label: "Mises à jour"
related_2_href: "/fr/changelog/"
related_2_label: "Notes de version"
related_3_href: "/fr/building/"
related_3_label: "Compiler les sources"
---

## Apps bureau en AppImage

Pour la plupart des apps, ouvrez **Bazaar**, la boutique, et cherchez un nom. Elle les installe depuis Flathub.

Les AppImages sont l’autre solution, car Beonux garde `/usr` en lecture seule. Chaque AppImage apporte ses propres bibliothèques et garde vos données dans les dossiers XDG habituels.

Beonux inclut `fuse2` et `fuse3`. Posez votre `.AppImage` dans `~/Applications`, rendez-le exécutable et lancez-le :

```bash
mv ~/Downloads/MyApp.AppImage ~/Applications/
chmod +x ~/Applications/MyApp.AppImage
~/Applications/MyApp.AppImage
```

## Pacman et AUR via Distrobox

Besoin de `pacman` ou d’outils AUR ? Créez un conteneur Arch dans votre dossier perso avec Distrobox et Podman. Le système hôte reste intact.

```bash
distrobox create --name dev --image docker.io/library/archlinux:latest
distrobox enter dev
```

Votre terminal est maintenant dans le conteneur. Installez-y vos outils. La dernière ligne ajoute l’éditeur Code à votre lanceur :

```bash
sudo pacman -Syu base-devel git code
distrobox-export --app code
```

Les mises à jour Beonux ne touchent jamais vos conteneurs ni vos fichiers perso.

## Les apps qui ont besoin de X11

Beonux n’inclut pas X11, un ancien système d’affichage. Steam et les autres apps qui en dépendent ne s’ouvrent pas, quelle que soit la façon de les installer.

## Couches système sysext

Posez des images d’extension signées dans `/var/lib/extensions/`. Lancez `systemd-sysext` pour les lier sur `/usr` sans reconstruire le système.

```bash
systemd-sysext status
sudo systemd-sysext refresh
```
