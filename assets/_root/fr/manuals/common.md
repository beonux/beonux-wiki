# Créez des apps pour Beonux

> Appuyez-vous sur les commandes, les couleurs et la sécurité de nos propres apps.

This manual is for people who build an app. beonux-common is the code that the apps of Beonux share, in Rust. It runs on other Linux desktops too, and the first two crates on a Mac.

| Crate | What it gives you | It needs |
| :--- | :--- | :--- |
| `beonux-common` | A lock for the process that reads a file, a way to its window, and lists of numbers and texts | Rust 1.85, and Linux 6.2 or a Mac for the lock |
| `beonux-texts` | Your app in English and French | Rust 1.85 |
| `beonux-look` | Colours, type and controls, in light and dark | Rust 1.92 and GTK 4.16 |

Each one works without the others. The first two need no other package.

## Add it to your app

The crates are not on crates.io yet. Name the repository in the `Cargo.toml` of your app:

```toml
[dependencies]
beonux-common = { git = "https://github.com/beonux/beonux-common" }
```

`beonux-texts` and `beonux-look` stand in the same repository, so the line is the same with their name.

## Read the file of a stranger

A film, a song or a PDF can come from anybody. A damaged one can take over the program that reads it. So let a second process read it, and give that process nothing else.

1. The window opens the file. It does not read it.
2. It makes a `Handover`, and starts the second process with `hand`.
3. The second process takes the open files with `received`.
4. It calls `lock`, before it reads the first byte. From there on it finds no other file, no network and no other program.
5. It reads the file, and sends what it made to the window.

The example [first_line](https://github.com/beonux/beonux-common/blob/4917c7eb0915712e65321a58d932157e9029affe/core/examples/first_line.rs) does all of this. It shows the first line of a file:

```sh
cargo run --example first_line -- README.md
```

Three rules keep it safe:

- **Lock first.** If `lock` gives an error, do not read the file. This happens on a Linux before 6.2, and in a Mac program without the App Sandbox.
- **Trust nothing.** What comes from the second process may be anything. Check each number before you use it.
- **Always listen.** One thread of the second process waits for the orders of the window. They bring the places in the shared memory back.

On a Mac the second process is a program of its own inside your app. Sign it with one right, `com.apple.security.app-sandbox`, and with nothing else. The system then closes it in at the start, and `lock` checks that. The window keeps its own signature.

A large picture or a piece of sound goes the same way as the line of the example. Beonux plays films in 4K like this. The [README](https://github.com/beonux/beonux-common/blob/4917c7eb0915712e65321a58d932157e9029affe/README.md#features) says what a locked process may do, and how a picture stays on the graphics card.

## Send numbers and texts

```rust
use beonux_common::fields::{Reader, Writer};

let mut writer = Writer::default();
writer.add_number(2);
writer.add_text("Commentary", 200); // at most 200 bytes, up to a whole letter
let bytes = writer.bytes();

let mut reader = Reader::new(&bytes);
assert_eq!(reader.number(), Some(2));
assert_eq!(reader.text(200), Some("Commentary"));
assert!(reader.is_over());
```

The reader gives a number or a text that lies inside the bytes, or nothing. Your app says what a number means.

## Show your app in French

Write the app in English. Put the French texts into a table, one in each line:

```rust
use beonux_texts::Language;

const FRENCH: &str = "Open = Ouvrir\nPage {} of {} = Page {} sur {}";

let language = Language::new("fr_FR.UTF-8", FRENCH);
assert_eq!(language.say("Open"), "Ouvrir");
assert_eq!(language.say("Page 2 of 9"), "Page 2 sur 9");
assert_eq!(language.say("Close"), "Close"); // not in the table
```

`Language::chosen` takes the language of the person who is signed in. A text that is not in the table stays English. `{}` stands for something that the computer puts in, such as a number.

## Make a window

```rust,no_run
use beonux_look::{button, menu, portal, style};
use gtk::prelude::*;

let make = || {
    let app = gtk::Application::new(Some("org.example.Notes"), Default::default());
    app.connect_startup(|_| style::install("")); // here goes the style sheet of your app
    app.connect_activate(|app| {
        let lines = [menu::Line { symbol: "document-open-symbolic", name: "Open", keys: "Ctrl O", action: "win.open" }];
        let bar = gtk::Box::new(gtk::Orientation::Horizontal, 8);
        bar.append(&menu::of("Menu", &lines));
        bar.append(&button::round("list-add-symbolic", "New note"));
        let window = gtk::ApplicationWindow::builder().application(app).title("Notes").child(&bar).build();
        window.add_css_class("beonux");
        window.present();
    });
    app
};
portal::run(make); // as app.run(), and a portal that does not answer keeps no window back
```

`portal::run` may start your app once more, without portals, so the code before it can run twice. It may also ask `make` for the app again. When the same app is just ending, the first call is lost.

Let your app end with a failure only after its `startup`. An earlier failure counts as a lost call.

Programs that your app starts would go without portals too. Call `portal::give_back(&mut command)` before you start one. Give `portal::context()` to GIO for an app that the desktop chooses. An app that allows several copies of itself skips the question when one runs already.

Some desktops lack a symbol that Beonux has. The buttons and the menu then take one that they know. For a `gtk::Image` of your own, write `symbol::known("emblem-web-symbolic")`.

The window follows the desktop between light and dark. Each control is at least 44 by 44 points and works with the keys. It tells its name to a screen reader. [Controls](https://github.com/beonux/beonux-common/blob/4917c7eb0915712e65321a58d932157e9029affe/docs/CONTROLS.md) says which one to take for what.

The "b" on the menu button is the mark of Beonux. The licence does not cover it. An app that is not a part of Beonux makes a `gtk::MenuButton` with a symbol of its own.

## When something goes wrong

| What you see | Why | What to do |
| :--- | :--- | :--- |
| `lock` gives an error | The Linux is older than 6.2, or it was built without Landlock | Do not read the file, and say so to the person |
| `lock` says "the App Sandbox is missing" | The Mac program has no signature with the App Sandbox | Sign it, as above |
| The second process finds no library | It loads one after the lock | Name its folder in `read`, such as `/usr/lib` |
| The picture stops after a few | Nobody listens to the orders, so no place comes back | Start the thread that calls `hear` |
| `hear` says "the reading process sent something unknown" | The two processes are not of the same version, or the file broke the second one | Close the file. The window itself is not harmed |
| The window has the colours of the desktop | The class is missing | `window.add_css_class("beonux")` |

[Coming from another crate](https://github.com/beonux/beonux-common/blob/4917c7eb0915712e65321a58d932157e9029affe/docs/COMPARISON.md) says when landlock, seccompiler or glycin is the better choice.
