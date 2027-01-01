# Sécurité et SSH

> Personne n’ouvre de session sur votre ordinateur depuis le réseau. Voici ce que Beonux ferme, et comment le vérifier.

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
