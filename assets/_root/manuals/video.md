# Video Player

> Resume films where you left off, and adjust the playback speed.

## Open a film

- Press a film in Files, or drop it on the window.
- Or start Video Player and choose one. The start page shows up to three films to go on with, and the four newest ones in your folder Videos.
- Or press Control + O. The menu has the same line.

On Beonux you can use Super in place of Control everywhere.

## While it plays

Move the mouse, touch the film or press a key, and the controls come. They go again while the film plays.

| Key | What it does |
| :--- | :--- |
| Space or K | Play or pause |
| Left, Right | 10 seconds back or forward |
| Home | To the beginning |
| Up, Down | Louder or quieter |
| M | Sound off or on |
| > and < | Faster or slower, from half to double speed |
| F, F11 or Control + F | Full screen |
| I | Small player |
| Escape | Leave the full screen or the small player |
| F10 | Menu |
| Control + O | Open a film |
| Control + W or Control + Q | Close the window |

The media keys of your keyboard work too, and so do the controls on the lock screen.

## Subtitles and other sounds

When a film has more than one sound, or subtitles, a button for them stands in the bar. The menu has the same list. No subtitles are shown until you choose some.

You can bring your own. Put a `.srt` or `.vtt` file with the same name beside the film. For `Holiday.mp4` that is `Holiday.srt`, or `Holiday.fr.srt`. The player offers up to eight.

## Go on where you stopped

Open the film again, and it goes on from there, also after you renamed or moved it. Video Player remembers the last 100 films, without their names. It forgets films under five minutes, and those you had almost finished.

**Forget where I stopped**, in the menu, empties the list. Close the film first.

## Colours

**Colours** in the menu has Beonux, Amber, Paper and Meadow. Beonux follows your desktop, light or dark.

## When something does not work

| What you read | What it means |
| :--- | :--- |
| This film is damaged | A part of the file is broken. Press a place behind it to go on. |
| This kind of film cannot be played | Your computer has nothing that reads it. Windows Media files (`.wmv`) never play. |
| This film is protected | Its maker does not let other players read it. |
| The pictures of this film are too large | They are larger than 8K. |
| This computer cannot open films safely | Video Player needs Linux 6.2 or later. It reads no film on an older one. |

Video Player sends nothing to the internet and plays no films from there.

## Where it keeps things

`~/.local/share/beonux-video` holds two small files: `places`, where you stopped, and `colours`, your choice. Delete the folder to begin again.
