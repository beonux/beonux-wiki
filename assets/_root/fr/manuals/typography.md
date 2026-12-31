# Lire et modifier le site des polices

> Trouvez une page, changez un texte et vérifiez-le avant tout le monde.

## Read

| You want | Do this |
| :--- | :--- |
| Another language | Choose it in the header. You stay on the same page. |
| Light or dark | Choose System, Porcelain or Dusk in the header. The browser remembers it. |
| To find something | Type in the search, or press <kbd>Ctrl</kbd> and <kbd>K</kbd>. On a Mac, press <kbd>Command</kbd> and <kbd>K</kbd>. |
| A page as text | Add `.md` in place of the last `/`, as in `/family.md`. |
| The fonts | Open Download. One ZIP has the seven fonts for a computer and their licences. |

## Write a page

You need what [the README](https://github.com/beonux/beonux-typography/blob/092aa51b69661dd283648067998ca21211420a77/README.md#requirements) names. Then:

1. Open the page in `pages/en`. The first lines, up to `---`, are its title, description, name in the menu, headline and first sentence.
2. Write below them. A heading begins with `## `.
3. Make the same change in `pages/fr`. Both need the same headings.
4. Run `make preview` and look at `http://127.0.0.1:8790/`.
5. Run `make check scripts`.

| `make check` says | It means |
| :--- | :--- |
| `title has … characters` | A title has at most 60 |
| `description has … characters` | A description has 110 to 160 |
| `French has … headings` | A heading is missing in one language |
| `broken link` | The page or heading does not exist |
| `picture not on cloudcdn.pro` | Pictures come from cloudcdn.pro only |

## Add a page

1. Write it in both languages.
2. Name it in `ORDER` in `tools/build_content.py`, where it belongs in the menu.
3. Run `make check scripts`.

## Change a size, a space or a colour

They are in `_layouts/styles.css`. Afterwards run `python3 tools/facts.py` and `make prove`, and commit the facts. Lean refuses a text whose contrast is below 7 to 1.

## Change a font

We make the fonts in [beonux-fonts](https://github.com/beonux/beonux-fonts), never here. Copy them from a commit whose checks are green, run `tools/small_fonts.py` as [DEVELOPMENT.md](https://github.com/beonux/beonux-typography/blob/092aa51b69661dd283648067998ca21211420a77/DEVELOPMENT.md) shows, and commit both.
