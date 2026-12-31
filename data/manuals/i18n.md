<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# beonux-i18n: user manual

`beonux-i18n check` reads files with English texts and their French. It says what is to repair, with the file, the line and the name of the rule:

```text
fr.txt:8: word: The word list has Écrans
    Displays
    Moniteurs
```

## The files

- **A plain file** has `English = French` on each line. Lines that begin with `#` are remarks.
- **A file that ends in `.json`** has `{"English": "French"}`. It may also have a context around it, `{"context": {"English": "French"}}`, for a word that means two things.

## What it finds

| Rule | Wrong | Right |
| :--- | :--- | :--- |
| `space` | `Nom:` or `Nom :` with a usual space | `Nom :` with U+00A0 before the mark, also before `; ? ! %` and inside `« »` |
| `apostrophe` | `N'arrêtez pas` | `N’arrêtez pas` |
| `quotes` | `Dites "oui"` | `Dites « oui »` |
| `dots` | `Patientez...` | `Patientez…` |
| `unit` | `2 MB` | `2 Mo`, and Ko, Go, To |
| `blank` | A blank at an end that the English does not have, or two in a row | The same blanks at both ends as in the English |
| `placeholder` | `{} files` became `Des fichiers` | Each `{}` and `%1` of the English, as often |
| `word` | `Moniteurs` for Displays | `Écrans`, as the [word list](../terms/fr.txt) has it |
| `empty` | A text without French | A note only. It does not fail the check |

`14:30`, `https://`, `%1` and `%H:%M` need no space, and the check leaves them alone.

Which keys write U+00A0 depends on the keyboard. You can also copy it from a text that has it.

## A text that must break a rule

Write a file of exceptions, one on each line, with the rule and the English text:

```text
word: Displays
```

```sh
beonux-i18n check --except exceptions.txt fr.txt
```

When nothing needs an exception any more, the check fails and names it, so the list stays short.

## In the CI of a program

The command ends with a number:

- 0: all is right
- 1: there is something to repair
- 2: the call is wrong, or it cannot read a file

So one line is enough:

```sh
beonux-i18n check languages/fr.txt
```

## Two more commands

- `beonux-i18n compare settings.txt shell.json` shows each English text that has more than one French form in your files. Texts with a context are left out.
- `beonux-i18n city Europe/London` prints `Londres`. A city without a French name keeps its own.
