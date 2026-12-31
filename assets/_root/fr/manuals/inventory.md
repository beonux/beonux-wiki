# Découvrez de quoi Beonux est fait

> Trouvez chaque composant, sa licence et son origine.

`beonux-inventory` tells you what a part of Beonux does, which licence it has and which project it comes from. It works without a network. Other programs can ask it too.

## Ask with the words you know

Type what the part does for you. You do not have to know its name.

```sh
beonux-inventory wifi
beonux-inventory photo
```

A slip does no harm: `passwrod` finds what looks after passwords.

Every word has to fit. So one more word gives you fewer answers:

```sh
beonux-inventory libheif photo
```

You can also ask for a licence, for an author, or for the address of a project:

```sh
beonux-inventory AGPL
beonux-inventory gitlab.gnome.org
```

## Read the answer

The answer is one line of JSON, so that other programs can read it. These are its fields:

| Field | What it tells you |
| :--- | :--- |
| `question` | What you asked |
| `found` | How many parts fit, also those that are not written out |
| `parts` | The best ones first, 20 at most |

And these are the fields of a part:

| Field | What it tells you |
| :--- | :--- |
| `id` | The name that no other part has |
| `name`, `version` | What it is called, and which version is in your Beonux |
| `kind` | An app, a library, a font, a driver and so on |
| `what` | What it does, in one sentence |
| `licence` | The licence of its own project |
| `source` | Where that project lives |

`"found":0` means that no part has all your words. Try one word less.

## Choose the language and the length

The answers come in the language of your computer, English or French. You can ask for the other one:

```sh
beonux-inventory --language fr imprimante
```

`--most` says how many parts to write:

```sh
beonux-inventory --most 3 font
```

Press Tab in bash, fish or zsh, and the shell offers you these options.

## Look into another list

The list of your Beonux is `/usr/share/beonux/inventory.json`. Name another one with `--file`, such as the list of a newer version:

```sh
beonux-inventory --file inventory.json wifi
```

## Ask from a program

Start it once without a word. Then write one question on each line, and read one line for each. It ends when you close its input. A line with damaged letters gets its answer too, most often `"found":0`.

```sh
printf 'wifi\nfonts\n' | beonux-inventory --most 8
```

## When something is wrong

| You see | What it means |
| :--- | :--- |
| `No such file or directory` | This computer has no list, for example because it does not run Beonux. Name one with `--file` |
| `something is missing behind it` | The option needs a value, such as `--most 3` |
| `--language takes en or fr` | There is no list in another language yet |
| `this is not UTF-8 text` | A word of your call has damaged letters. Type it again |
| Another message with the name of a file | The list is damaged or of another format. It is refused as a whole, so you never get half an answer |

The program ends with 1 in these cases. It ends with 0 when it answered, also when it found nothing.

`man beonux-inventory` says the same in short.
