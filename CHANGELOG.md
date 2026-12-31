# Changelog

All notable changes to this project will be documented in this file.

## [0.0.1] - unreleased

### Highlights

* **From the first start to a repair**: how to try, install and use Beonux, in English and French.
* **A search that answers**: it quotes the handbook, and runs in your browser.

### Changes

- Use the darker accent `#393D8F` and the lighter quiet text `#B6B6CF` of the desktop. Every pair of text and background now reaches 7:1.
- Correct twenty lines of the handbook, take the newest Terminal manual, and give each page a title and a description that a search shows whole.
- Run the tests on a Mac in CI too.
- Measure the complexity of the JavaScript in `make check`, with the limits of the Python code, and split the long functions.
- Read every command on every page of the documentation in `make check`, not only on four pages, and hold the licence of every file in CI.
- Keep the texts of the two licences that some manuals have in `LICENSES/`.
- Twenty-four manuals, among them those of the desktop, System Settings, Beonux AI, the window manager, the icons, the wallpapers, the Mac app, the updates and the list of parts. The quality report has to name every page.
- `make test` no longer writes the quality report again. It fails when the report is out of date, and `make quality` writes it.
- Give the manuals of our own apps and parts a page each, word for word from their repositories. CI says when one is newer there. A line or section with the mark `<!-- not yet -->` stays out until a finished image has shown it.
- Show one row of ten windows through both computers of the opening. It glides to its end and back without a stop, each new window opens with a small pop, and the computers are larger.
- Stand every page on a plain ground. The picture behind them had no maker whom we know.
- Search as in Beonux: Ctrl + K, Command + K or the field at the top open the launcher, the best place is chosen, and Enter opens it. Answers still come from these pages, in your browser.
- Use the colours and the controls of Beonux, as on beonux.com: every text reaches a contrast of 7 to 1.
- Let more connections wait for the server of the browser tests, so that a busy computer no longer makes a page look broken.
- The handbook gets the address docs.beonux.com. It goes online with the launch.
- List everything that comes from other people, with a reason for each, and hold the number of packages in `make check`.
- Check every link in the Markdown files and between the finished pages in `make check`.
- Show how to check who signed the work, with the public keys in `KEYS.asc`.
- Name what the file search really serves, use the French names of System Settings in French, and leave out the command hints until they are tried in our own terminal.
- Show how to add the Beonux key to a PC once, with pictures, in place of the advice to turn Secure Boot off.
- Load the film of the opening once its window comes into view, not before.
- Hold the format of the Python code in CI, next to its style. Two programs that were longer than 500 lines are split, and a function whose description only repeats its name no longer passes.
- Say plainly what No Security means on a Mac with a T2 chip, and how to undo it. Drop the start menu entries, the second kernel and the live system of the old USB image. A check now compares the names of menu entries too.
- Initial `v0.0.1` release.
- Say only what the image has: one volume for your files instead of three, one file of kernel rules, and no network or disk queues. A check now compares files, volumes and programs on the pages with the source of the image.
- Cut the stylesheet of 1,800 lines into parts of at most 282, joined by the build. The pages get the same file as before.
- Split the last long functions, so no program needs an exception for complexity any more. Tests hold the length of programs and functions, and the golden ratio of spaces, text sizes and widths.
- Take out the Lean proofs that were copied from another repository and proved nothing about this one.
- Check a download and write a USB stick with the files that the release has, and drop the old ISO builder.
- Show the fingerprint of our public key beside the steps that check a download.
- Say that only Audio Player isn’t out yet, now that Video Player plays films in a test image.
- Stop saying that Beonux goes online only after the first sign-in.
- Call System Settings by one French name, the one that the system shows.
- Keep the moving picture of the opening whole in every window, from a large display to a small phone. A check measures it.
- Keep every word whole and every button in reach on a 320-pixel phone, and check it on each page.
- Give the opening the header, sizes and places of beonux.com, so that nothing jumps between the sites. A check measures it.
- Compare every shortcut in the handbook with the keys of the desktop, on each build and on GitHub.
- Link to the credits of the photographers in the footer.
- Follow standards v0.0.28. Diagrams say what they show, in light and dark, and a check keeps them so.
- Measure every Python script, also the ones that a test starts, and cover each of their lines with a test. The old check counted three scripts. The tests found faults, now mended: the layout check gives a slow browser time to start and reads the text after a picture in a menu, and the search index keeps a comment in a code block out of the headings.
- Correct what the image does: Beonux has its own window manager, Files opens with Super + E, the start partition is 1 GB, and `beonux-upgrade` has no `slots` command. Add Bazaar, `beonux-update`, and the apps that need X11.
- Give every heading a name, so that the lists on a page, the search and the links between pages open the right section. 92 links led nowhere, and the build now stops at one.
- Rewrite the search descriptions, and name the author in the footer.
- Darken links on light pages from `#4349C8` to `#363BA2`, for a contrast of at least 7 to 1.
- Keep French signs such as : and ? on the line of their word. The generator had made their no-break spaces plain.
- Check the Python code with ruff in CI. Functions that are still too complex are listed in `ruff.toml`, and that list may only get shorter.
- Open faster on a phone: load small font files, ask for the opening picture early, and keep the page still while it loads. The fonts are the current ones, with the x in one piece.
- Print every page on A4, in the golden ratio, without menus or buttons, and without a grey ground.
- Refuse to go live while a picture or film of the site is not online.
- Name every test after what is true when it passes, and check the names of tests and functions in `make check`.
- Get ready to publish wiki.beonux.com on Cloudflare, with a preview for each pull request. An address that does not exist shows a page in its own language.
- Take out files that the generator adds and that are empty or describe a service that does not exist, and name the security contact.
- Say in search results what the handbook is for, and no longer that Beonux is for Intel Macs, which nobody has tried yet.
- Send the three remaining security headers that the website standard asks for.
