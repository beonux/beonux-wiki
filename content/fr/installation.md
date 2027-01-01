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
footer_note: "Beonux allie vitesse CachyOS, mises à jour A/B sûres, Niri et IA locale."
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
cur_install: " aria-current=\"page\""
cur_quickstart: ""
cur_config: ""
cur_apps: ""
cur_hardware: ""
cur_manuals: ""
cur_arch: ""
cur_ai: ""
cur_security: ""
cur_trouble: ""
cur_build: ""
cur_changes: ""
title: "Installer Beonux | Beonux Wiki"
description: "Vérifiez votre PC et le téléchargement, créez la clé USB, puis installez Beonux étape par étape. Sauvegardez d’abord vos fichiers."
keywords: "installer beonux, cle usb, ventoy, rufus"
translation_key: "install"
headline: "Installer Beonux"
lead: "Essayez Beonux depuis une clé USB, sans toucher à votre disque. Installez-le ensuite s’il vous convient."
crumb: "Installer Beonux"
group_label: "Démarrer"
toc_1: "Ce qu’il vous faut"
toc_1_id: "ce-qu-il-vous-faut"
toc_2: "Vérifier le fichier téléchargé"
toc_2_id: "verifier-le-fichier-telecharge"
toc_3: "Écrire la clé USB"
toc_3_id: "ecrire-la-cle-usb"
toc_4: "Démarrer sur la clé USB"
toc_4_id: "demarrer-sur-la-cle-usb"
toc_5: "Lancer l’installateur"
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
related_1_label: "PC et Mac"
related_2_href: "/fr/quickstart/"
related_2_label: "Premiers pas"
related_3_href: "/fr/changelog/"
related_3_label: "Notes de version"
---

## Ce qu’il vous faut

Installez Beonux sur un vrai ordinateur plutôt que dans une machine virtuelle. Il doit démarrer en UEFI. Prévoyez 30 Go de disque et une clé USB de 16 Go ou plus.

Nous conseillons 8 Go de mémoire, et nous testons avec 4 Go dans une machine virtuelle. Les cartes NVIDIA ne sont pas encore prises en charge.

**Sur un PC avec Windows, commencez par ceci.** Trouvez votre clé de récupération BitLocker et gardez-la ailleurs que sur ce PC. [Ajoutez ensuite la clé de Beonux](#ajoutez-la-cle-de-beonux-une-seule-fois), une seule fois.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | `x86-64-v3`, 64 bits (Intel Haswell ou plus récent ; Mac Intel pas encore testés) | AMD Ryzen ou Intel Core |
| Mémoire | 4 Go (le minimum testé) | 8 Go ou plus |
| Carte graphique | Intel ou AMD, pas encore NVIDIA | Intel ou AMD |
| Disque | 30 Go | SSD / NVMe 50 Go+ |
| Clé USB | 16 Go | 16 Go ou plus, USB 3.0 |
| Réseau | Aucun pour installer | Câble ou Wi-Fi |

## Vérifier le fichier téléchargé

Dès la publication, ouvrez les [versions de Beonux](https://github.com/beonux/beonux-core/releases). Prenez quatre fichiers : l’image `beonux-v0.0.1.raw.xz`, `SHA256SUMS`, `SHA256SUMS.asc` et notre clé publique, `beonux-release.pub`. Mettez-les dans un même dossier. Sur Linux, ouvrez-y un terminal et tapez :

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

La liste porte une seconde signature, conçue pour résister aussi aux ordinateurs quantiques. Pour vérifier les deux, voyez [qui a signé](https://github.com/beonux/beonux-core/blob/e42d34ae2e7c83e36478153ef6f44c7c6c7c746f/docs/VERIFYING.md) (en anglais).

Votre machine virtuelle demande un .iso ? Prenez plutôt `beonux-v0.0.1.iso.xz` : c’est le même fichier sous un autre nom.

Décompressez-le : vous obtenez un seul fichier, `beonux-v0.0.1.iso`. Choisissez-le comme image disque, et choisissez UEFI. Ce que vous y changez disparaît quand vous éteignez la machine.

## Écrire la clé USB

Sous Windows ou sur un Mac, suivez le [guide USB sur beonux.com](https://beonux.com/fr/live-usb/#usb). Les commandes ci-dessous sont pour Linux.

**Ceci efface tout le disque que vous nommez, sans rien redemander.** La première ligne affiche vos disques. Trouvez la clé par sa taille et son modèle. Mettez ensuite son nom à la place de /dev/sdX.

```bash
lsblk -d -o NAME,SIZE,MODEL,TRAN
image=beonux-v0.0.1.raw.xz
xz -dc "$image" | sudo dd of=/dev/sdX bs=4M iflag=fullblock conv=fsync status=progress
```

## Ajoutez la clé de Beonux, une seule fois

Le démarrage sécurisé (Secure Boot) ne laisse démarrer que ce que votre PC connaît. Il ne connaît pas encore Beonux : vous ajoutez donc notre clé à sa liste. Une seule fois suffit. Le démarrage sécurisé reste activé, et Windows garde ses propres clés.

Secure Boot est déjà désactivé, ou votre ordinateur n’en a pas ? Passez cette partie.

**Avant de commencer.** Sur un PC avec Windows, retrouvez votre [clé de récupération BitLocker](https://support.microsoft.com/fr-fr/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6). Gardez-la ailleurs que sur ce PC. Windows peut la demander après ce changement.

1. Branchez la clé USB de Beonux. Démarrez votre PC et ouvrez ses réglages de démarrage, souvent appelés BIOS. Appuyez sur la touche que l’écran indique, souvent F2 ou Suppr.
2. Ouvrez **Secure Boot**, puis la page de ses clés.
3. Cherchez la liste nommée **db** ou **Authorized Signatures**. Certains menus ne la montrent qu’après le choix **Custom**.

   ![La liste sur notre ordinateur d’essai. Elle propose d’ajouter une clé, Enroll Signature, ou d’en supprimer une.](https://cloudcdn.pro/beonux/v1/images/home/key-list-0.0.1.webp)

4. Choisissez d’ajouter une clé depuis un fichier. Sur la clé USB, ouvrez le dossier **beonux-key**, puis choisissez **beonux.cer**.

   ![Le dossier beonux-key sur notre ordinateur d’essai. Le fichier beonux.cer est choisi.](https://cloudcdn.pro/beonux/v1/images/home/key-file-0.0.1.webp)

5. Enregistrez le changement et redémarrez. Notre ordinateur d’essai appelle cela **Commit Changes and Exit**.

   ![Beonux après le redémarrage, avec le démarrage sécurisé activé. L’écran montre l’heure et demande le mot de passe.](https://cloudcdn.pro/beonux/v1/images/home/key-start-0.0.1.webp)


**Toujours refusé ?** Le menu a peut-être pris un autre fichier sans rien dire. Recommencez et choisissez bien **beonux.cer**.

**Ajoutez, ne remplacez rien.** Les clés déjà présentes font démarrer Windows, et certaines cartes graphiques en ont besoin pour afficher une image.

Votre menu propose seulement de les effacer ou de les remplacer, ou n’a pas cette liste ? Cet ordinateur ne peut pas encore démarrer Beonux 0.0.1. Quittez sans enregistrer : rien n’a changé.

**Pour retirer la clé,** ouvrez la même liste, trouvez la ligne « Beonux Secure Boot » et supprimez-la. Lisez d’abord le nom : certains menus suppriment aussitôt, sans rien demander. Laissez les autres. Beonux ne démarre alors plus sur ce PC.

**Ce que nous avons essayé.** Les images viennent d’un ordinateur virtuel. Nous y avons ajouté la clé, démarré Beonux, puis retiré la clé. Nous ne l’avons pas encore fait sur un vrai PC.

Chaque fabricant nomme ce menu à sa façon : le vôtre sera différent.

**Sur un Mac Intel avec une puce T2,** on ne peut pas ajouter de clé. Voyez [Mac Intel avec une puce T2](/fr/hardware/#mac-intel-avec-une-puce-t2).

## Démarrer sur la clé USB

Allumez l’ordinateur avec la clé USB branchée, et ouvrez son menu de démarrage. Sur la plupart des PC, appuyez aussitôt sur F12, F11, F9 ou Échap. Sur un Mac Intel, maintenez Option. Choisissez ensuite la clé USB.

Tapez le mot de passe `beonux`. L’écran en demande ensuite un nouveau, deux fois. Il ne sert que pour la clé USB.

Beonux démarre en anglais, avec un clavier américain. Dans ce premier mot de passe, évitez donc A, Q, Z, W, M et les chiffres.

Pour passer au français, ouvrez **System Settings**. Choisissez **Layout** sous Keyboard, et **Language** sous General. La langue change à la prochaine connexion.

Essayez le clavier, l’écran, le son et le réseau. Votre disque reste tel quel jusqu’à l’installation. **Ce que vous enregistrez sur la clé n’est pas chiffré.** Elle sert à essayer et à installer, pas à travailler.

Pour savoir si Beonux convient à cet ordinateur, ouvrez un terminal et tapez la ligne ci-dessous. Elle demande votre mot de passe, et le disque s’il y en a plusieurs. Elle vérifie la clé, nomme le disque et ne change rien.

```bash
sudo beonux-install --dry-run
```

## Lancer l’installateur

**Tout le disque est effacé, avec chaque système et chaque fichier, Windows compris.** Faites d’abord une sauvegarde. Branchez votre portable, et gardez du papier et un stylo.

Choisissez **Installer Beonux** dans la fenêtre d’accueil, ou ouvrez-le depuis le lanceur. En anglais, le bouton s’appelle **Install Beonux**. Dans un terminal, tapez `sudo beonux-install`. Il vous demande ensuite, étape par étape :

1. **Votre mot de passe.** Celui que vous avez choisi sur la clé. La clé USB est ensuite vérifiée, en une minute ou deux.
2. **Le disque.** Vous choisissez s’il y en a plusieurs, ou si le seul est branché en USB. Chacun montre son numéro, sa taille et son nom.
3. **Le clavier.** Tapez son nom court, comme `us`, `gb`, `fr` ou `de`. Tapez ensuite quelques lettres pour l’essayer. Si elles sont justes, appuyez sur Entrée. Sinon, tapez `non` et choisissez de nouveau.
4. **Une phrase secrète, deux fois.** Elle ouvre le disque à chaque démarrage. Prenez au moins 8 caractères, sans accents, et sans `^`, `` ` `` ni `~`.
5. **La dernière question.** Elle nomme encore le disque. Tapez `EFFACER`, en majuscules, pour commencer. Toute autre réponse arrête tout, et rien n’a changé.
6. **L’écriture.** Elle prend quelques minutes et ne peut pas être arrêtée. Gardez la fenêtre ouverte.
7. **La clé de récupération.** Notez-la sur papier, puis retapez-la. Vous avez cinq essais.

Quand l’écran dit « Beonux est installé », retirez la clé USB et redémarrez.

**Fenêtre fermée trop tôt ?** L’écriture continue, mais vous ne verrez pas la clé de récupération. Attendez la fin, puis réinstallez pour en obtenir une nouvelle.

### Démarrer depuis votre disque

Tapez la phrase secrète du disque. L’ordinateur la vérifie pendant quelques secondes. Si elle est fausse, attendez le retour du champ.

Ouvrez ensuite la session avec le mot de passe `beonux`, et choisissez-en un nouveau. Celui de la clé n’a pas suivi.

Vos fichiers et vos réglages restent sur la clé. Seuls la langue et le clavier suivent, et les fichiers du Wi-Fi sur un Mac.

**Gardez la clé de récupération en lieu sûr.** Elle ouvre le disque si vous oubliez la phrase secrète. Tapez-la dans le même champ, en minuscules et avec ses tirets. Si vous perdez les deux, personne ne peut l’ouvrir.

**Ne copiez pas la clé USB à la main sur un disque.** L’ordinateur ne saurait plus les distinguer. L’installateur donne à chaque disque ses propres numéros.
