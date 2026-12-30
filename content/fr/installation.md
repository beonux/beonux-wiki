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
footer_note: "Beonux OS allie vitesse CachyOS, mises à jour A/B sûres, Niri et IA locale."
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
description: "Vérifiez votre PC et le téléchargement, créez la clé USB, puis installez Beonux étape par étape. Sauvegardez d’abord vos fichiers."
keywords: "installer beonux, cle usb, ventoy, rufus, calamares"
translation_key: "install"
headline: "Installer Beonux"
lead: "Essayez Beonux depuis une clé USB, sans toucher à votre disque. Installez-le ensuite s'il vous convient."
crumb: "Installer Beonux"
group_label: "Démarrer"
toc_1: "Ce qu'il vous faut"
toc_1_id: "ce-qu-il-vous-faut"
toc_2: "Vérifier le fichier téléchargé"
toc_2_id: "verifier-le-fichier-telecharge"
toc_3: "Écrire la clé USB"
toc_3_id: "ecrire-la-cle-usb"
toc_4: "Lancer la session Live"
toc_4_id: "lancer-la-session-live"
toc_5: "Lancer l'installateur"
toc_5_id: "lancer-l-installateur"
prev_href: "/fr/"
prev_label: "Accueil"
next_href: "/fr/quickstart/"
next_label: "Premiers pas"
md_url: "/fr/installation.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/installation.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/hardware/"
related_1_label: "Mac et Zen 4"
related_2_href: "/fr/configuration/"
related_2_label: "Vitesse et réglages"
related_3_href: "/fr/ai-search/"
related_3_label: "IA locale et recherche"
---

## Ce qu'il vous faut

Installez Beonux sur un vrai ordinateur plutôt que dans une machine virtuelle. Prévoyez 30 Go de disque et une clé USB de 8 Go.

Nous conseillons 8 Go de mémoire, et nous testons avec 4 Go dans une machine virtuelle. Le pilote de NVIDIA n'est pas encore inclus, et aucune carte NVIDIA n'a été essayée.

**Sur un PC avec Windows, commencez par ceci.** Trouvez votre clé de récupération BitLocker et gardez-la ailleurs que sur ce PC. Désactivez ensuite Secure Boot, car Beonux n'est pas signé pour lui.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | 64-bit `x86-64-v3` (Intel ; Mac Intel pas encore testés) | AMD Ryzen Zen 4 (`znver4`) |
| Mémoire | 4 Go (le minimum testé) | 8 Go ou plus |
| Carte graphique | Intel ou AMD | Intel ou AMD |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 8 Go USB 3.0 | 16 Go USB 3.0 |
| Réseau | Connexion Internet pour l'installation en ligne | Câble ou Wi-Fi |

## Vérifier le fichier téléchargé

Dès la publication, ouvrez les [versions de Beonux](https://github.com/beonux/beonux-core/releases). Prenez quatre fichiers : le système de votre processeur, `SHA256SUMS`, `SHA256SUMS.asc` et [notre clé publique](https://github.com/beonux/beonux-core/blob/540e8de3134329e393188ea73d00f76b8ad82179/mkosi.extra/usr/share/beonux/keys/beonux-release.pub). Mettez-les dans un même dossier. Sur Linux, ouvrez-y un terminal et tapez :

```bash
gpg --import beonux-release.pub
gpg --verify SHA256SUMS.asc SHA256SUMS
sha256sum --ignore-missing -c SHA256SUMS
```

La réponse à la deuxième ligne nomme une clé. Son empreinte doit être celle-ci. La page des versions de beonux.com la montre aussi. Arrêtez-vous si les deux diffèrent.

```text
E6A8 C8FD EBD4 A081 C22C
58F9 6BA7 11AF 81E1 56AE
```

GnuPG prévient aussi qu’il ne connaît pas encore cette clé. C’est normal. Sous Windows ou sur un Mac, suivez les [étapes sur beonux.com](https://beonux.com/fr/release/#verify).

## Écrire la clé USB

Sous Windows ou sur un Mac, suivez le [guide USB sur beonux.com](https://beonux.com/fr/live-usb/#usb). Les commandes ci-dessous sont pour Linux.

**Ceci efface tout le disque que vous nommez, sans rien redemander.** La première ligne affiche vos disques. Trouvez la clé par sa taille et son modèle. Mettez ensuite son nom à la place de /dev/sdX.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
image=beonux-v3_0.0.1.raw.zst
zstd -dc "$image" | sudo dd of=/dev/sdX bs=4M iflag=fullblock conv=fsync status=progress
```

## Lancer la session Live

Choisissez la clé dans le menu UEFI. Sur un Mac Intel, maintenez Option au démarrage. Fermez la fenêtre d’installation pour essayer le clavier, l’écran, le son et le réseau. Laissez les disques internes démontés.

## Lancer l'installateur

Sauvegardez le disque cible. Inspectez le matériel, puis lancez l’installation guidée. Vérifiez le nom du disque avant de confirmer son effacement.

```bash
beonux-install --detect
sudo beonux-install
```
