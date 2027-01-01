# Un souci ? Commencez ici.

> Lisez ce qui a échoué. Réglez un écran noir ou remettez le bureau à neuf.

## Lire les erreurs du démarrage

Appuyez sur **Échap** pendant le logo de démarrage pour voir les lignes texte. Une fois connecté, listez les erreurs dans Terminal :

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Corriger un écran noir

L’écran reste noir ? Essayez une autre prise ou un autre câble pour l’écran. Les cartes NVIDIA ne sont pas encore prises en charge.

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
