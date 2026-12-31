# Architecture of the handbook

`beonux-wiki` is the handbook of Beonux at docs.beonux.com, in English and French.
It is a folder of texts and a few programs that turn them into fixed pages.

## From a text to a page

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    MAN["<b>Manuals</b><br/>docs/USER-MANUAL.md of each part"]:::ingress
    TXT["<b>Our texts</b><br/>content/ and content/fr/"]:::ingress
    COPY["<b>Copy</b><br/>tools/manuals.py"]:::control
    INDEX["<b>Search files</b><br/>tools/build_search.py"]:::control
    SSG["<b>Pages</b><br/>ssg, then tools/finish_site.py"]:::control
    CHECK["<b>Checks</b><br/>make test"]:::security
    LIVE["<b>docs.beonux.com</b><br/>fixed files"]:::storage
    MAN --> COPY
    COPY --> INDEX
    TXT --> INDEX
    INDEX --> SSG
    SSG --> CHECK
    CHECK --> LIVE
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. The way of a text to the reader. The manuals of our apps are copied
first, then every text goes the same way.

**Legend:** blue is what people write, amber is a program that makes something,
green is a check, grey is what is kept or published. A solid line shows the
order.

**Terms & units:** ssg: our own program that makes websites. CI: continuous
integration, the checks GitHub runs.

## Where the texts come from

`content/` holds the English pages, and `content/fr/` the French ones under the
same names. `data/manuals.toml` names the manual of each app and part, with the
commit it was read from. `tools/manuals.py` copies them word for word, so a
manual is corrected in its own repository. There, `<!-- not yet -->` on a line or
on a heading keeps that part out, until a finished image has shown it. CI asks
on every push whether a newer one exists, and fails when it does.

`data/keys.toml` and `data/image.toml` list the shortcuts and the files that the
pages name. `make check` compares the pages with them, and CI compares them with
`beonux-core`.

## How a page looks

`_layouts/` holds the frame of a page: its head, its header and its footer.
`index.html` is for the homepage and `doc.html` for every other page.
`styles/` holds the look in small files, and the build joins them in the order
of their names into `_layouts/styles.css`. Edit the small files, never the
joined one. `a-controls.css`, `b-launcher.css` and `r-row.css` are the same on
all Beonux websites, so that buttons, search and the opening look alike.

Pictures come only from cloudcdn.pro. A picture that is online is never
replaced: a new one gets a new name.

## Search

`tools/build_search.py` reads the finished texts and writes
`assets/search-en.json` and `assets/search-fr.json`. `assets/docs-search.js`
asks them in the browser of the reader. What a person types is sent nowhere.
The same program writes a plain copy of each page and `llms.txt` to
`assets/_root/`, for programs that read instead of people.

These files are committed. `make check` fails when they do not fit the texts.

## What is checked

`make test` builds the site and opens every page in a real browser, narrow and
wide. It measures how easy a text is to read, whether a finger hits each
button, and whether a moving picture fits the window. `make coverage` shows
that a test runs every line of our Python and JavaScript. `fuzz/` sends made-up
texts to the programs that read our files.

## How it goes online

`.github/workflows/pages.yml` has two jobs. The first one builds and checks the
site, and packs it with a checksum. The second one compares the checksum and
publishes the pack on Cloudflare, so what goes online is what was checked. It
never builds anything itself. A pull request gets a preview that search engines
leave alone. Only a change of `main` reaches the public address, and only when
every picture is online.

The published files are fixed pages. There is no server program of ours, no
account and no database.

## What must stay true

1. A sentence about Beonux is one that a finished image has shown.
2. Both languages say the same, and one never waits for the other.
3. The build gives the same files each time, and `make release` compares two.
4. A package from elsewhere needs the owner's yes by name.
