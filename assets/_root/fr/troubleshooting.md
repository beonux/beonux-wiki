# Dépannage

> Lisez les logs du boot, revenez au bon slot, réglez un écran noir ou remettez vos configs à neuf.

## Lire les erreurs du boot

Appuyez sur **Échap** pendant le logo de boot pour voir les lignes texte. Une fois connecté, listez les erreurs dans Kitty :

```bash
journalctl -p 3 -xb
systemctl --failed
systemctl --user --failed
```

## Repartir sur le bon slot

Tenez **Espace** au démarrage pour ouvrir `systemd-boot`. Choisissez l'entrée Beonux précédente ou **Beonux Recovery**. Puis fixez ce slot :

```bash
beonux-upgrade slots
sudo beonux-upgrade rollback
```

## Corriger un écran noir

Sur la clé Live, choisissez **Beonux Live (Safe graphics)** si l'écran reste noir. Sur un MacBook Air 2019, prenez toujours l'entrée **Apple Intel T2**.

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
