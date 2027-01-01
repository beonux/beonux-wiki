<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Passkeys on this computer: user manual

A passkey signs you in to a website without a password for that website. Beonux keeps it inside the security chip of your computer.

## Before the first one

**Your passkeys stay on this computer.** When it breaks, or its security chip is cleared, they are gone. Nobody can bring them back.

So give every website a second way in:

- a passkey on your phone
- a security key
- the codes that the website offers for that case

In this version passkeys are for websites. You sign in to the computer itself with its password, as before.

## Make a passkey

1. Go to the settings of your account on the website and choose to make a passkey. Websites also call it a security key.
2. When the browser asks where to keep it, choose the security key.
3. A window of the computer asks **Make a passkey for this website?** and shows the name of the website. Read the name. When it is right, type the password of the computer.

With a fingerprint reader that is set up, the window should take your finger as well. That was not tried yet.

You have 60 seconds. After that the question goes away, and you can start again.

## Sign in

Choose to sign in with a passkey. The window asks **Sign in to this website?** Read the name, and type the password of the computer.

The window comes every time, so nobody can sign in while you are away. **When it comes and you did not ask for it, cancel it.**

The end of the name says whose website it is: `bank.com.login.example.org` belongs to `example.org`, not to a bank.

## See and remove passkeys

System Settings lists your passkeys, and removes one after it asked for your password. Remove it on the website as well, otherwise the website keeps asking for it.

## When something does not work

| What happens | What it means |
| :--- | :--- |
| The browser finds no security key | The computer has no TPM 2.0, or it is turned off in the settings that come before the system starts. Macs with a T2 chip have none that Linux can use. Use a phone or a security key |
| The browser asks for a security key, and no window of the computer comes | This computer has no passkey for that website. Touch the security key that has it, or cancel and sign in another way |
| The website does not know the passkey | It was removed there. Remove it here too, and make a new one |
| System Settings speaks of an earlier account | The passkeys are from before your home folder was made. An administrator decides whether they are yours |

Technicians find more in the journal: `journalctl -u beonux-passkey`. It names no website and no account.
