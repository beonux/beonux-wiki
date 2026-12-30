# Un souci ? Commencez ici.

> Lisez ce qui a échoué et revenez à la version qui marchait. Réglez un écran noir ou remettez le bureau à neuf.

## Lire les erreurs du boot

Appuyez sur **Échap** pendant le logo de boot pour voir les lignes texte. Une fois connecté, listez les erreurs dans Kitty :

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Démarrer la version qui marchait

Maintenez **Espace** au démarrage. Une liste s'ouvre : choisissez l'entrée Beonux précédente, ou **Beonux Recovery**. Une fois la session ouverte, faites de cette version celle qui démarre :

```bash
beonux-upgrade status
sudo beonux-upgrade rollback
```

## Corriger un écran noir

Sur la clé Live, choisissez **Beonux Live (Safe Graphics / nomodeset)** si l'écran reste noir. Sur un MacBook Air 2019, prenez toujours l'entrée **Apple T2**.

Vérifiez le GPU et le shell dans Kitty :

```bash
ls -la /dev/dri
journalctl --user -u dms.service -b
```

## Remettre le bureau à neuf

Beonux garde des copies propres dans `/usr/share/beonux`. Déplacez un fichier cassé et relancez le script de premier login :

```bash
mv ~/.config/niri/config.kdl ~/.config/niri/config.kdl.bak
/usr/libexec/beonux-first-login
```
