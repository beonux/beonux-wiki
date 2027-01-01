# Terminal

> Tapez vos commandes, voyez tout de suite celle qui a échoué et relancez-la.

A terminal is a window in which you give commands by writing them. Beonux Terminal opens with your usual shell, and reads the files of your shell as always.

## Each command is a block

A command, what it wrote, its result and its time belong together. A command that failed has a red line at its left. It says so with its code: "Failed after 0.02 s (code 3)". One that you ended yourself with Ctrl C says "Stopped".

- **Choose a block** with Ctrl Shift ↑ and ↓. Esc lets go of it.
- **Its menu** opens with Ctrl Shift Enter: copy the output, copy the command, or run it again.
- **Mark a part** with the mouse. With a finger, rest on a word and move on.

Blocks work in bash, zsh, fish and Nushell. Other shells work too, only without blocks. A shell that you start by hand inside another one is a single block. It has all that you do in it.

## Keys

On Beonux, Super does the same as Ctrl and Shift together for T, N, W, F, C, V, + and −.

| Keys | What they do |
| :--- | :--- |
| Ctrl Shift T, N, W | New tab, new window, close the tab |
| Ctrl Tab, Ctrl Shift Tab | Next tab, the one before |
| Ctrl Shift O, E | Another shell beside this one, or below it |
| Ctrl Alt and an arrow | Go to the shell that way |
| Ctrl Alt Shift and an arrow | Move the border that way |
| Ctrl Shift M | This shell alone, and all of them again |
| Ctrl Shift F | Find |
| Ctrl Shift C, V | Copy, paste |
| Ctrl Shift R | Run the block again |
| Ctrl +, Ctrl −, Ctrl 0 | Larger, smaller, usual letters |
| Shift Page Up, Page Down, End | Back, forward, to the end |
| Ctrl and a click | Open a link |

## Several shells in one tab

Choose **Shell beside** or **Shell below** in the menu, or press the keys above. The new shell starts in the same folder. The one with the frame gets what you type; a click goes to another.

Pull the line between two to give one of them more room. If there is no room for another one, you hear the bell.

Ctrl Shift W closes the shell in use, and the tab with the last one. The cross in the tab closes all of its shells.

## After a restart

If the computer restarts or the terminal stops, the next start brings your windows back. You get the tabs, the shells side by side, and their folders. What ran in them does not start again. If you closed the windows yourself, the next start is empty.

The text does not come back, because it may hold a password. Nothing of it is written to the disk.

If you want it back, set `keep-text = yes`. Then the last 1,000 lines of each shell lie in `~/.local/state/beonux-terminal`, where only you can read them. They go when you close the last window.

## Pictures

Programs can show pictures between the text, such as `kitten icat photo.png` or `magick photo.png sixel:-`. A picture scrolls with its lines and grows with the letters. In tmux, Sixel works at once. `kitten icat` needs `set -g allow-passthrough on` in the settings of tmux.

The terminal never opens a file because a program names it, so programs send the picture itself. All pictures of a shell together have 64 MB, and the oldest go first. Pictures that move are not shown.

## Notices and progress

A program can tell you something while you look elsewhere, such as an AI agent that waits for you. You see it as a notice of the desktop, and its tab gets a ring. A click on the notice goes to the tab. If you look at the tab already, nothing happens.

A command that ran for 10 seconds or more also tells you its end, if you look elsewhere. The notice names only the first word of the command, because the others may hold a password.

A program that says how far it has come has a line under the name of its tab.

To try it, write this and go to another tab:

```sh
sleep 12
sleep 3; printf '\033]9;Hello\007'
printf '\033]9;4;1;38\007'; sleep 5; printf '\033]9;4;0\007'
```

## Closing

If a command still runs, the window asks once. Enter and Esc keep the command. Only the button **Close** ends it.

## Settings

Write them into `~/.config/beonux-terminal/settings`. A change counts at once, and what you leave out stays as it is:

```ini
letters = 13             # pixels, from 8 to 55
font = Beonux Sans Mono  # one in which all letters are equally wide
lines = 10000            # above the screen, for new tabs, 100000 at most
theme = system           # or light, or dark
notices = yes            # or no: none on the desktop
keep-text = no           # or yes: the text comes back after a restart
```

The program never writes this file. A size that you chose with a key holds for that window only.

## Many windows at once

All windows share one limit for their work. The window that you use comes first. The others show what is new a little later, after about a second at most. Nothing is lost.

## When something does not work

| What you see | What it means |
| :--- | :--- |
| This program cannot start | The program behind `-e` is not there, or may not run. Its name stands behind the colon |
| A command makes no block | Its shell does not mark commands: see above |
| A very long output is no block | Its first lines have left the history, and a part is never copied as the whole. Set `lines` higher |
| A setting changes nothing | The line makes no sense to the program. The journal names it: `journalctl --user -b \| grep beonux-terminal` |
| No picture | The program asks for a kind of picture that this terminal does not know, such as one that moves |

Beonux Terminal uses no network. A program can put text on the clipboard, but it cannot read it.

`beonux-terminal --help` has the options of the command line. On another desktop than Beonux, let `beonux-terminal --prepare-graphics` run once after the sign-in: it gets the graphics chip ready, shows nothing, and ends. The very first window then needs 13 MB and not 53.
