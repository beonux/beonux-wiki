# Lecteur audio

> Déposez vos morceaux dans Musique, retrouvez-les en quelques lettres et écoutez.

## Your music

Put your songs into your folder Music. They appear by themselves, by album, artist and song. Audio Player only reads the files: it never changes, moves or deletes one.

It plays MP3, FLAC, Ogg, Opus, AAC, ALAC, WAV and AIFF. It does not play Windows Media files (`.wma`) or bought songs with copy protection.

## Find and play

Press a song to play it. The songs after it on the page follow. A few letters in **Search** find songs, albums and artists; capitals and accents do not count.

| Key | What it does |
| :--- | :--- |
| Space | Play or pause |
| Control + Right, Control + Left | Next song, previous song |
| M | Sound off or on |
| Control + F | Search |
| Escape or Control + [ | The page before |
| F or F11 | Full screen |
| I | Small player |
| F10 | Menu |
| Control + W or Control + Q | Close the window, and stop the music |

On Beonux you can use Super in place of Control. The media keys of your keyboard work too, and so do the controls on the lock screen.

## The page to listen

Press the cover in the bar. You see the cover, the controls and the songs that follow. Press one of those to go there.

**Visualization** in the menu puts one of ten looks in the place of the cover. They move with the music.

## Playlists

- Press **+** beside a song, or on the page of an album, to put it into a playlist.
- On the page of a playlist you can change its name, take songs out, and carry a line by its grip. A press on the grip asks where the line goes.
- **Undo** takes your changes back, and also brings back a playlist that you have just deleted.
- **Save as a file** writes an `.m3u8` file, which other players can open. You can open `.m3u` and `.m3u8` files from other players as well.

A song keeps its playlists when you move its file.

## Order, equalizer and colours

The menu has the rest: shuffle, repeat, an equalizer and the colours of the window. The equalizer has ten sliders and four ready settings. One set of colours comes from the cover of the album that plays.

## When something does not work

| What you read | What it means |
| :--- | :--- |
| No music yet | There are no songs in your folder Music |
| This song is damaged | A part of the file is broken. The next song plays |
| Nothing on this computer can read this kind of song | The kind of file is not known here |
| This song is not there any more | The file was moved, or its disk is away. The song comes back with the file |
| This computer cannot open songs safely | Audio Player needs Linux 6.2 or later. It reads no song on an older one |
| This computer has nothing that plays sound | No sound server is running |

Audio Player sends nothing to the internet.

## Where it keeps things

`~/.local/share/beonux-music` holds your playlists and the list of your songs in `index`, and an older copy in `index.old`. Keep these two when you move to another computer. The files `colours`, `look` and `equalizer` hold your choices. Your music stays in its own folder.
