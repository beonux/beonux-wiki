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
cur_apps: ""
cur_hardware: ""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: " aria-current=\"page\""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Sécurité et SSH | Beonux Wiki"
description: "Voyez ce qui protège un ordinateur Beonux : aucun port ouvert, un pare-feu strict, SSH post-quantique, heure signée et root verrouillé."
keywords: "nftables, zero port, ssh post-quantique, mlkem768, ntpd-rs"
translation_key: "security"
headline: "Sécurité et SSH"
lead: "Personne n’ouvre de session sur votre ordinateur depuis le réseau. Voici ce que Beonux ferme, et comment le vérifier."
crumb: "Sécurité et SSH"
group_label: "Le fonctionnement"
toc_1: "Rien n’écoute les autres ordinateurs"
toc_1_id: "rien-n-ecoute-les-autres-ordinateurs"
toc_2: "Clés SSH post-quantiques"
toc_2_id: "cles-ssh-post-quantiques"
toc_3: "Heure signée et noms des sites"
toc_3_id: "heure-signee-et-noms-des-sites"
toc_4: "Compte root verrouillé"
toc_4_id: "compte-root-verrouille"
prev_href: "/fr/ai-search/"
prev_label: "IA locale et recherche"
next_href: "/fr/troubleshooting/"
next_label: "Dépannage"
md_url: "/fr/security.md"
edit_href: "https://github.com/beonux/beonux-wiki/blob/main/content/fr/security.md"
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

## Rien n’écoute les autres ordinateurs

Beonux coupe `sshd` et charge un pare-feu `nftables` strict dans `/etc/nftables.conf`. Le pare-feu jette tout trafic entrant inconnu.

Contrôlez vos ports actifs et vos règles quand vous voulez :

```bash
ss -tulnp
sudo nft list ruleset
```

Sur un système sain, chaque ligne nomme 127.0.0.53 ou 127.0.0.54. Cette partie cherche des noms pour vos propres programmes.

## Clés SSH post-quantiques

Pour vos appels SSH sortants, Beonux préfère `mlkem768x25519-sha256`. Cet échange de clés associe ML-KEM-768 et X25519. Il protège les sessions d’aujourd’hui contre un déchiffrement plus tard. Les vieux serveurs gardent un repli classique X25519.

Vérifiez la règle active en une ligne :

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

## Heure signée et noms des sites

Beonux règle l’heure avec `ntpd-rs` et Network Time Security (NTS). NTS prouve que la réponse vient bien du serveur de temps. Il coupe aussi LLMNR et mDNS.

Votre box cherche les adresses des sites. Cloudflare peut le faire par une connexion chiffrée (DNS-over-TLS). Ouvrez Paramètres système, puis **Confidentialité et sécurité**, et activez **DNS privé**.

Beonux peut alors ne plus trouver par leur nom les appareils de la maison ou du bureau. Désactivez-le pour ouvrir la page de connexion du Wi-Fi d’un hôtel.

## Compte root verrouillé

Beonux bloque le compte `root` dès le build. Votre compte perso passe par `sudo` via le groupe `wheel`. Les règles noyau cachent aussi les pointeurs et limitent `dmesg` et eBPF.
