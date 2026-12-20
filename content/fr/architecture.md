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
cur_arch: " aria-current=\"page\""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Mises à jour A/B | Beonux Wiki"
description: "EROFS + dm-verity en lecture seule, double slot A/B, Btrfs /home et retour arrière auto."
keywords: "erofs, dm-verity, a/b, beonux-upgrade, btrfs"
translation_key: "architecture"
headline: "Mises à jour A/B"
lead: "Beonux verrouille le système, met à jour un slot libre et revient en arrière seul."
crumb: "Mises à jour A/B"
group_label: "Cœur et IA locale"
toc_1: "Découpage du disque"
toc_1_id: "decoupage-du-disque"
toc_2: "Lancer une mise à jour"
toc_2_id: "lancer-une-mise-a-jour"
toc_3: "Revenir en arrière"
toc_3_id: "revenir-en-arriere"
toc_4: "Mettre à jour la partition secours"
toc_4_id: "mettre-a-jour-la-partition-secours"
prev_href: "/fr/hardware/"
prev_label: "Mac et Zen 4"
next_href: "/fr/ai-search/"
next_label: "IA locale et recherche"
md_url: "/fr/architecture.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/feat/v0.0.1/content/fr/architecture.md"
schema: "page"
changefreq: "weekly"
layout: "doc"
related_1_href: "/fr/changelog/"
related_1_label: "Notes de version"
related_2_href: "/fr/apps/"
related_2_label: "Apps et conteneurs"
related_3_href: "/fr/ai-search/"
related_3_label: "IA locale et recherche"
---

## Découpage du disque

Beonux sépare les fichiers système de vos données et de vos gros modèles IA. Le dossier `/usr` reste en lecture seule sur EROFS avec contrôle SHA-256 `dm-verity`.

| Volume | Format | Point | Contenu |
| --- | --- | --- | --- |
| EFI | `vfat` (2 Go) | `/efi` | `systemd-boot` et noyaux UKI |
| Slot A & B | `EROFS` + `dm-verity` | `/usr` | Images OS en lecture seule |
| `@home` | `Btrfs` (`zstd:1`) | `/home` | Vos fichiers, AppImages, Distrobox |
| `@var` | `Btrfs` (`zstd:1`) | `/var` | Logs, caches, Podman |
| `@ai_models` | `Btrfs` (`nodatacow`) | `/var/lib/ai-models` | Gros modèles GGUF |

Comme vos modèles vivent dans `@ai_models`, un retour arrière ne les efface jamais.

## Lancer une mise à jour

`beonux-upgrade` est un outil Rust léger qui contrôle les hash et remplit le slot libre pendant que vous travaillez.

```bash
beonux-upgrade status
beonux-upgrade slots
beonux-upgrade check
sudo beonux-upgrade update
```

Votre session active ne bouge pas avant le prochain redémarrage.

## Revenir en arrière

Au boot, `beonux-health.service` vérifie les services clés avant de valider le nouveau slot. Après trois échecs, le chargeur repart tout seul sur l'ancien slot sain.

Vous pouvez aussi revenir à la main :

```bash
sudo beonux-upgrade rollback
```

## Mettre à jour la partition secours

Actualisez la partition de secours avec contrôle SHA-256 :

```bash
sudo beonux-upgrade recovery --manifest SHA256SUMS --recovery-dir /efi/EFI/Linux
```
