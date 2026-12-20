# Security and SSH

> Beonux blocks all inbound traffic, turns off SSH login, locks root, and prefers post-quantum SSH keys.

## Zero open network ports

Beonux ships with `sshd` off and a strict `nftables` firewall in `/etc/nftables.conf`. The firewall drops all unknown inbound packets by default.

Verify your live socket list and firewall rules any time:

```bash
ss -tulnp
sudo nft list ruleset
```

If you turn on the optional local AI service, it binds only to loopback `127.0.0.1:11434`.

## Post-quantum SSH client keys

When you connect out with SSH, Beonux prefers `mlkem768x25519-sha256` first. This hybrid key swap pairs ML-KEM-768 with X25519 to guard sessions against future decryption. Older servers still connect using standard X25519.

Check your active SSH policy with one command:

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

## Signed time and encrypted DNS

Beonux uses `ntpd-rs` with Network Time Security (NTS) to check your clock against signed time servers. It also turns on DNS-over-TLS in `systemd-resolved` and disables LLMNR and mDNS.

## Locked root and kernel guards

Beonux locks the `root` account at build and install time. Your user account runs admin tasks through `sudo` via the `wheel` group. Kernel sysctl guards also hide kernel pointers, restrict `dmesg`, and block unprivileged eBPF.
