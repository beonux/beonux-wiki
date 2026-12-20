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
cur_install: " aria-current=\"page\""
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Installer Beonux | Beonux Wiki"
description: "Prérequis matériel, contrôle SHA-256, clé USB et installation de Beonux OS."
keywords: "installer beonux, cle usb, ventoy, rufus, calamares"
translation_key: "install"
headline: "Installer Beonux"
lead: "Testez Beonux sur clé USB sans toucher à votre disque, puis installez vite."
crumb: "Installer Beonux"
group_label: "Démarrer"
toc_1: "Ce qu'il vous faut"
toc_1_id: "ce-quil-vous-faut"
toc_2: "Vérifier le hash ISO"
toc_2_id: "verifier-le-hash-iso"
toc_3: "Graver la clé USB"
toc_3_id: "graver-la-cle-usb"
toc_4: "Lancer la session Live"
toc_4_id: "lancer-la-session-live"
toc_5: "Lancer l'installateur"
toc_5_id: "lancer-linstallateur"
prev_href: "/fr/"
prev_label: "Accueil"
next_href: "/fr/quickstart/"
next_label: "Premiers pas"
md_url: "/fr/installation.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/fr/installation.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/hardware/"
related_1_label: "Mac et Zen 4"
related_2_href: "/fr/configuration/"
related_2_label: "Vitesse et réglages"
related_3_href: "/fr/troubleshooting/"
related_3_label: "Dépannage"
---

## Ce qu'il vous faut

Installez Beonux sur un vrai PC pour un GPU fluide et un son net. Prévoyez 3 Go de RAM, 30 Go de disque et une clé USB de 8 Go. Pour un usage fluide, visez 8 Go de RAM et un SSD de 50 Go.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel ou MacBook Air 2019) | AMD Ryzen Zen 4 (`znver4`) |
| RAM | 3 Go | 8 Go ou plus |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 8 Go USB 3.0 | 16 Go USB 3.0 |
| Réseau | Web pour l'install en ligne | Câble ou Wi-Fi |

## Vérifier le hash ISO

Contrôlez toujours la somme SHA-256 avant de graver la clé USB. Cela prouve que le fichier vient bien du projet.

```bash
shasum -a 256 -c beonux-live-0.0.1-x86_64.iso.sha256
./scripts/verify-iso.sh beonux-live-0.0.1-x86_64.iso
```

## Graver la clé USB

Choisissez l'outil adapté à votre OS actuel. Sous Linux, listez vos disques avant de copier l'ISO :

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
sudo ./scripts/flash-usb.sh beonux-live-0.0.1-x86_64.iso /dev/sdX
```

Sous Windows, utilisez Rufus en mode ISO ou balenaEtcher. Sous macOS, prenez balenaEtcher. Vous pouvez aussi poser l'ISO sur une clé Ventoy.

## Lancer la session Live

Ouvrez le menu UEFI au démarrage et choisissez votre clé USB. Sur un Mac Intel, gardez la touche Option (Alt) enfoncée.

Le menu Live offre quatre choix :

1. **Beonux Live (CachyOS BORE)** pour la plupart des PC AMD et Intel.
2. **Beonux Live (Apple Intel T2)** pour le MacBook Air 2019.
3. **Beonux Live (noyau LTS)** pour un vieux PC.
4. **Beonux Live (mode graphique sûr)** si l'écran reste noir.

L'ISO Live ne monte jamais votre disque interne. Les logs restent en RAM pour un test sans risque.

## Lancer l'installateur

Ouvrez le lanceur avec **Super + Espace** puis cliquez sur **Install Beonux OS**. `beonux-install` vérifie `x86-64-v3`, valide un disque entier libre et contrôle le SHA-256. Un profil `beonux-calamares` existe aussi pour Btrfs et le chiffrement LUKS2.

En terminal, utilisez `beonux-install` pour écrire une image A/B prête :

```bash
beonux-install --detect
sudo beonux-install --disk /dev/nvme0n1
```

Lisez ensuite [Premiers pas](/fr/quickstart/) pour les touches utiles.
