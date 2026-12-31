# qrc

> Transformez un texte ou un mot de passe Wi-Fi en code QR pour un téléphone.

`qrc` writes a text as a QR code. It is a program for the terminal, and it needs no network. For the library see [the page on docs.rs](https://docs.rs/qrc).

## A first code

```sh
printf 'https://example.com' | qrc
```

The code stands in the terminal, ready for the camera of a phone. The text always comes from standard input. Other programs can read the command lines of a computer, and a code for Wi-Fi holds a password.

## A picture

```sh
printf 'https://example.com' | qrc --format svg > code.svg
printf 'https://example.com' | qrc --format png --size 1024 > code.png
```

Take SVG for a page or for print, as it is sharp at every size. Take PNG where SVG does not work.

| Option | What it does | Without it |
| :--- | :--- | :--- |
| `--format svg`, `png`, `terminal` | What to write. A PNG does not go to a terminal | `terminal`, or `svg` when the output goes to a file |
| `--size PIXELS` | Width and height, with the light border that a scanner needs. The most is 4096 | 512 |
| `--level L`, `M`, `Q`, `H` | How much may be damaged: about 7, 15, 25 or 30 percent. More makes the code larger | `M` |
| `--shape square`, `rounded`, `circle`, `diamond` | The shape of the small squares | `square` |
| `--help`, `--version` | Show the options, or the version | |

bash, fish and zsh offer the options and their values on Tab.

## Codes for a phone

A phone knows what to do with some texts:

| For | Text |
| :--- | :--- |
| A page | `https://example.com` |
| Wi-Fi | `WIFI:T:WPA;S:Home;P:secret;;` |
| A letter | `mailto:somebody@example.com` |
| A call | `tel:+441632960000` |

In the name or the password of a Wi-Fi, write `\` before `\`, `;`, `,`, `:` and `"`.

A shell keeps what you type. To leave no password there, put the text in a file and write `qrc < file`.

## When a code cannot be scanned

- Leave the light border around it, and do not cut it away.
- Print it at least 2 cm wide. A long text needs more, because its squares are smaller.
- Take a higher `--level` when a logo or dirt covers a part.
- Keep it dark on light. Some scanners do not read light on dark.

## Messages

`qrc` ends with 0 when the code is written, and with 1 when something is wrong. The reason goes to standard error. A code holds up to 7,089 digits, or 2,953 bytes, at the level L.
