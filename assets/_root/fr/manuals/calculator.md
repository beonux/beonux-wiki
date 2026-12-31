# Calculatrice

> Calcule une opération entière pendant que vous la tapez, sans arrondir en route.

Type a whole sum and read the answer while you type.

## A sum

`(1250 × 1.2 + 7) ÷ 3` goes in as it stands, from the keyboard or from the keys on the screen. `*` and `/` on the keyboard become `×` and `÷`. Enter or `=` ends the sum.

After that, a number begins a new sum, and a sign such as `+` goes on with the answer.

| You type | You get | Why |
| :--- | :--- | :--- |
| `2+3×4` | 14 | Times goes before plus |
| `2(3+4)` | 14 | The sign for times may be left out |
| `200+10%` | 220 | The percentage is one of what stands before it |
| `2^3^2` | 512 | The upper power is worked out first |
| `√9` | 3 | |
| `(1+2` | 3 | A bracket at the end may stay open |

## Exact, or nearly

Calculator does not round on the way. `1 ÷ 3 × 3` is 1. An answer that is too long for the window begins with `≈`. The next sum still goes on with the exact number.

Only a root that never ends stops, after 40 digits.

## Points and commas

Calculator reads and writes numbers as your region does it: `1,000` is a thousand in English and one in French. Where a point or comma could mean two things, Calculator does not guess. It says that the sign does not fit.

## More keys

The button in the bar, or Ctrl and K, shows the keys for brackets, root and power.

## Units

Press the button for units, or Ctrl and U. Choose the kind, such as length, and the two units. The answer goes from the first into the second. The button between them swaps them.

There are 75 units of 12 kinds:

- length, area and volume
- weight, force and pressure
- time and speed
- energy and power
- temperature
- data

There is no money, as Calculator never asks the internet for a rate.

## Earlier sums

Ctrl and H shows the sums of this window. Press one to use it again. They are gone when you close the window, and Ctrl, Shift and Delete forgets them at once.

## Keys

| Key | What it does |
| :--- | :--- |
| Enter, = | End the sum |
| Escape | Begin again |
| Ctrl+Shift+C | Copy the answer |
| Ctrl+K | Show the keys for brackets, root and power |
| Ctrl+U | Units |
| Ctrl+H | Earlier sums |
| Ctrl+Shift+Delete | Forget the earlier sums |
| Ctrl+W, Ctrl+Q | Close the window |

## When there is no answer

| Calculator says | What it means |
| :--- | :--- |
| Something is still missing. | A number or a bracket has to follow |
| "," does not fit here. | This sign has no meaning at this place |
| Nothing can be divided by zero. | |
| A number below zero has no square root. | |
| The power has to be a whole number. | `2^0.5` is written `√2` |
| The answer is too long to show. | It has thousands of digits |

## In a terminal

`beonux-calculator sum "12.5 * 4"` writes the answer and opens no window. An answer that is not exact begins with `≈` here too. The program ends with 0, or with 1 and the reason when there is no answer.
