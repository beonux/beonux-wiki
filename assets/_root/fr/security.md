# Sécurité et SSH

> Beonux bloque les ports entrants, coupe sshd, verrouille root et préfère les clés SSH post-quantiques.

## Zéro port réseau ouvert

Beonux coupe `sshd` et charge un pare-feu `nftables` strict dans `/etc/nftables.conf`. Le pare-feu jette tout trafic entrant inconnu.

Contrôlez vos ports actifs et vos règles quand vous voulez :

```bash
ss -tulnp
sudo nft list ruleset
```

Si vous lancez l'IA locale en option, elle écoute juste sur `127.0.0.1:11434`.

## Clés SSH post-quantiques

Pour vos appels SSH sortants, Beonux préfère `mlkem768x25519-sha256`. Cet échange unit ML-KEM-768 et X25519 pour protéger vos flux dans le temps. Les vieux serveurs gardent un repli classique X25519.

Vérifiez la règle active en une ligne :

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

## Heure signée et DNS chiffré

Beonux règle l'heure via `ntpd-rs` avec Network Time Security (NTS) contre des serveurs signés. Il active aussi DNS-over-TLS et coupe LLMNR et mDNS.

## Compte root verrouillé

Beonux bloque le compte `root` dès le build. Votre compte perso passe par `sudo` via le groupe `wheel`. Les règles noyau cachent aussi les pointeurs et limitent `dmesg` et eBPF.
