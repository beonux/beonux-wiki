# Polices Beonux

> Beonux Sans, sa version pour le terminal, et des caractères pour d’autres langues, les symboles et les emojis.

For people who write, design or build a website. On Beonux the fonts are there already, and every app lists them.

## Which One to Take

| For | Take | Folder |
| :--- | :--- | :--- |
| Text on a screen, forms, small labels | Beonux Sans | [beonux-sans](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/beonux-sans) |
| Titles | Beonux Display | [beonux-display](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/beonux-display) |
| Long reading and quiet titles | Beonux Serif | [beonux-serif](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/beonux-serif) |
| Terminals and code | Beonux Sans Mono | [beonux-sans-mono](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/beonux-sans-mono) |
| Other scripts, symbols and emoji | Beonux Sans, with the name of the script | [beonux-sans-languages](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/beonux-sans-languages) |

The [typography guide](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/docs/TYPOGRAPHY.md) has sizes and weights.

## Put Them on Your Computer

Get the files first. **Code**, then **Download ZIP**, on [the page of this repository](https://github.com/beonux/beonux-fonts) does it without Git.

- **Linux:** copy the `.ttf` files you want into `~/.local/share/fonts`, then run `fc-cache -f`.
- **macOS:** open a `.ttf` file and choose **Install**.
- **Windows:** right-click a `.ttf` file and choose **Install**.

Start the app again if it does not list them. To take a font away, delete its files, or remove it in Font Book or the font settings.

## On a Website

Take the `.woff2` files from [fonts/web](https://github.com/beonux/beonux-fonts/blob/4b15359205c70f82a587afc48775ebbb4f102880/fonts/web) and serve them from your own address:

```css
@font-face {
  font-family: "Beonux Sans";
  src: url("/fonts/NAME.woff2") format("woff2");
  font-display: swap;
}
```

## Coming from Another Font

Install the Beonux fonts first and keep the old ones until you are content. Nothing here changes a file of yours.

### From Inter

Beonux Sans comes from Inter 4.1, and a line of text keeps its length. These stay the same:

- the width of every letter, and the kerning
- the line height
- the weights from 100 to 900
- the optical sizes from 14 to 32
- the OpenType features, such as `tnum` and `ss01`

1. In your CSS or your design, put `"Beonux Sans"` in the place of `"Inter"` or `"Inter Variable"`. Leave weights, sizes and features as they are.
2. Your lines break at the same words as before. Only the drawing of some letters is another one: the l has a tail and the G a spur.
3. Look for icons. Inter has signs at private code points (U+E000 and on), and Beonux Sans has none of them.

### From Noto

Beonux Sans draws Latin, Greek and Cyrillic. Every other script has a font of its own with the name of the script, made from Noto: `Noto Sans Arabic` becomes `Beonux Sans Arabic`. Install the ones you need. Lines get a different length, because Noto Sans has other widths.

### From Another Terminal Font

1. Choose `Beonux Sans Mono` in the settings of your terminal or editor.
2. It has no ligatures: `->` stays two characters.
3. It has the lines and blocks for frames, and no icons of Nerd Fonts or Powerline. If your prompt shows boxes, name your old font second, where your terminal takes a list, or turn the icons off.

### For All Apps on Linux

Put this into `~/.config/fontconfig/conf.d/60-beonux.conf`. Beonux has it already.

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <alias binding="strong"><family>sans-serif</family><prefer><family>Beonux Sans</family></prefer></alias>
  <alias binding="strong"><family>monospace</family><prefer><family>Beonux Sans Mono</family></prefer></alias>
</fontconfig>
```

`fc-match :family=sans-serif` then says `Beonux Sans`. To go back, delete that file.

## What You May Do

The fonts are under the SIL Open Font License. You may use them for anything, paid work too, and put them into documents, apps and websites.

You may not sell a font by itself. A changed font needs another name than "Beonux". Keep the `OFL.txt` beside a font that you pass on.

## When Something Looks Wrong

Say in [an issue](https://github.com/beonux/beonux-fonts/issues) which letter, which font and which app, with a picture.
