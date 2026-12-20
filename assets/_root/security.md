# Security & PQC SSH

> Defense in depth by default: zero listening ports, default-deny nftables, hybrid post-quantum SSH key agreement, and encrypted Network Time Security.

## Zero listening ports & nftables

Beonux ships with `sshd.service` disabled and a strict default-deny inbound firewall at `/etc/nftables.conf`:

- **Input chain policy:** `drop` (allows only `lo`, `established,related`, required ICMPv6 neighbor discovery, and DHCPv6 client responses).
- **Forward chain policy:** `drop`.
- **Verification:** Run `ss -tulnp` on a fresh boot to verify zero exposed network listeners. (When you enable the optional local AI daemon, `llama-server` binds strictly to loopback `127.0.0.1:11434`.)

```bash
ss -tulnp
sudo nft list ruleset
```

## Post-quantum SSH key agreement

`/etc/ssh/ssh_config.d/10-beonux-pqc.conf` configures the OpenSSH client to prefer NIST FIPS 203 hybrid post-quantum key exchange before classical fallbacks:

```text
Host *
    KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512,curve25519-sha256,curve25519-sha256@libssh.org
```

Verify effective client configuration with:

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

**Scope:** This policy applies to outbound OpenSSH key exchange. Older servers gracefully negotiate the classical X25519 fallback.

## Encrypted time sync (NTS) & AppArmor

- **Network Time Security (`ntpd-rs`):** `/etc/ntpd-rs/ntp.toml` authenticates clock synchronization via NTS against `time.cloudflare.com`, `nts.netnod.se`, and `ptbtime1.ptb.de`, replacing unauthenticated NTP.
- **DNS-over-TLS (`systemd-resolved`):** `/etc/systemd/resolved.conf.d/10-beonux-dot.conf` enables opportunistic DNS-over-TLS and disables LLMNR/mDNS spoofing vectors.
- **AppArmor:** Enabled at boot via `10-beonux.preset`.

## Kernel hardening & locked root

- The `root` account is locked at build and install time; administrative tasks use your user account in the `wheel` group via `sudo` (`/etc/sudoers.d/10-wheel`, mode `0440`).
- `/usr/lib/sysctl.d/99-beonux-hardening.conf` restricts kernel pointers, `dmesg`, unprivileged eBPF, `kexec_load`, `ptrace`, and hardlink/symlink attacks.
