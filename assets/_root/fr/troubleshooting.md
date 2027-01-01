# Un souci ? Commencez ici.

> Lisez ce qui a échoué et revenez à la version qui marchait. Réglez un écran noir ou remettez le bureau à neuf.

## Lire les erreurs du démarrage

Appuyez sur **Échap** pendant le logo de démarrage pour voir les lignes texte. Une fois connecté, listez les erreurs dans Terminal :

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Démarrer la version qui marchait

Maintenez **Espace** au démarrage. Une liste s'ouvre : choisissez la version précédente de Beonux. Une fois la session ouverte, faites de cette version celle qui démarre :

```bash
beonux-update --keep
```

## Corriger un écran noir

Si l’écran reste noir après une mise à jour, [démarrez la version qui marchait](#demarrer-la-version-qui-marchait). S’il l’était dès le premier démarrage, essayez une autre prise ou un autre câble pour l’écran. Les cartes NVIDIA ne sont pas encore prises en charge.

Vous pouvez ouvrir un terminal avec **Super + Entrée** ? Cherchez alors la puce graphique, et lisez ce que le bureau a écrit :

```bash
ls -la /dev/dri
journalctl --user -u dms.service -b
```

## Remettre le bureau à neuf

Beonux garde des copies propres dans `/usr/share/beonux`. Déplacez un fichier cassé et relancez le script de première connexion :

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
