# Installer Beonux

> Essayez Beonux depuis une clé USB, sans toucher à votre disque. Installez-le ensuite s'il vous convient.

## Ce qu'il vous faut

Installez Beonux sur un vrai ordinateur plutôt que dans une machine virtuelle. Prévoyez 30 Go de disque et une clé USB de 8 Go.

Nous conseillons 8 Go de mémoire, et nous testons avec 4 Go dans une machine virtuelle. Le pilote de NVIDIA n'est pas encore inclus, et aucune carte NVIDIA n'a été essayée.

**Sur un PC avec Windows, commencez par ceci.** Trouvez votre clé de récupération BitLocker et gardez-la ailleurs que sur ce PC. [Ajoutez ensuite la clé de Beonux](#ajoutez-la-cle-de-beonux-une-seule-fois), une seule fois.

| Matériel | Minimum | Idéal |
| --- | --- | --- |
| CPU | `x86-64-v3`, 64 bits (Intel Haswell ou plus récent ; Mac Intel pas encore testés) | AMD Ryzen Zen 4 (`znver4`) ou Intel plus récent |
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

## Ajoutez la clé de Beonux, une seule fois

Le démarrage sécurisé (Secure Boot) ne laisse démarrer que ce que votre PC connaît. Il ne connaît pas encore Beonux : vous ajoutez donc notre clé à sa liste. Une seule fois suffit. Le démarrage sécurisé reste activé, et Windows garde ses propres clés.

**Avant de commencer.** Sur un PC avec Windows, retrouvez votre [clé de récupération BitLocker](https://support.microsoft.com/fr-fr/windows/find-your-bitlocker-recovery-key-6b71ad27-0b89-ea08-f143-056f5ab347d6). Gardez-la ailleurs que sur ce PC. Windows peut la demander après ce changement.

1. Branchez la clé USB de Beonux. Démarrez votre PC et ouvrez ses réglages de démarrage.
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

## Lancer la session Live

Choisissez la clé dans le menu UEFI. Sur un Mac Intel, maintenez Option au démarrage. Fermez la fenêtre d’installation pour essayer le clavier, l’écran, le son et le réseau. Laissez les disques internes démontés.

## Lancer l'installateur

Sauvegardez le disque cible. Inspectez le matériel, puis lancez l’installation guidée. Vérifiez le nom du disque avant de confirmer son effacement.

```bash
beonux-install --detect
sudo beonux-install
```
