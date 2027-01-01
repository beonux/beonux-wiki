# Security and SSH

> Nobody signs in to your computer from the network. Here is what Beonux closes, and how to check it yourself.

## Nothing listens to other computers

Beonux ships with `sshd` off and a strict `nftables` firewall in `/etc/nftables.conf`. The firewall drops all unknown inbound packets by default.

Verify your live socket list and firewall rules any time:

```bash
ss -tulnp
sudo nft list ruleset
```

On a healthy system, every line names 127.0.0.53 or 127.0.0.54. That part looks up names for your own programs.

## Post-quantum SSH client keys

When you connect out with SSH, Beonux prefers `mlkem768x25519-sha256` first. This hybrid key swap pairs ML-KEM-768 with X25519 to guard sessions against future decryption. Older servers still connect using standard X25519.

Check your active SSH policy with one command:

```bash
ssh -G example.invalid | grep '^kexalgorithms '
```

## Signed time and name lookups

Beonux uses `ntpd-rs` with Network Time Security (NTS) to set your clock. NTS proves that the answer comes from the time server. `systemd-resolved` leaves LLMNR and mDNS off.

Your router looks up the addresses of websites. For encrypted lookups (DNS-over-TLS) at Cloudflare, open System Settings, then **Privacy & security**, and turn on **Private lookups**.

While it is on, Beonux may not find devices at home or at work by name. Turn it off to reach the sign-in page of a hotel’s Wi-Fi.

## Locked root and kernel guards

Beonux locks the `root` account at build and install time. Your user account runs admin tasks through `sudo` via the `wheel` group. Kernel sysctl guards also hide kernel pointers, restrict `dmesg`, and block unprivileged eBPF.
