"""Hold what the pages say about the inside of Beonux to the source of the image.

`data/image.toml` lists each system file, volume and program that a page names, and every name in code
marks on the page about speed and tuning, with the file of beonux-core that shows it and the words in it.
Without an argument the pages are compared with that list. With the folder of beonux-core, the list
is compared with the image too, so a setting that goes away there is found here.
"""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Every name on this page is a claim about the image.
TUNING = "configuration.md"
CODE = re.compile(r"^```\w*\n(.*?)^```|`([^`\n]+)`", re.DOTALL | re.MULTILINE)
SYSTEM = re.compile(r"(?<![\w.~/@-])(?:/(?:usr|etc|var|run)/[\w./-]*\w|@[a-z]\w+|beonux-[a-z]+(?:-[a-z]+)*(?![\w.]))")
# A name in bold that begins with Beonux is a page of the settings or an entry of the start menu.
MENU = re.compile(r"\*\*(Beonux [^*:]+)\*\*")


def named(page, text):
    """The names on one page that must be in the image."""
    for block, span in CODE.findall(text):
        yield from SYSTEM.findall(block or span)
        if span and page.name == TUNING:
            yield span
    yield from MENU.findall(text)


def page_faults(root, listed):
    """Name what a page says and the list does not hold, and a line of the list that no page needs."""
    seen = set()
    # The manuals speak for their own repositories, and are checked there.
    for page in sorted(path for path in (root / "content").rglob("*.md") if path.parent.name != "manuals"):
        for name in named(page, page.read_text()):
            seen.add(name)
            if name not in listed["image"] and name not in listed["elsewhere"]["names"]:
                yield f"{page.relative_to(root)}: {name} is not in data/image.toml"
    for name in sorted({*listed["image"], *listed["elsewhere"]["names"]} - seen):
        yield f"data/image.toml: no page names {name}"


def image_faults(listed, core):
    """Name each listed line that the source of the image does not show any more."""
    for name, (place, words) in listed["image"].items():
        file = core / place
        if not file.is_file() or words not in file.read_text():
            yield f"{name}: {place} in beonux-core does not show “{words}”"


def main(arguments):
    """Stop the build on any fault."""
    listed = tomllib.loads((ROOT / "data/image.toml").read_text())
    found = list(page_faults(ROOT, listed))
    for folder in arguments:
        found += image_faults(listed, Path(folder))
    if found:
        raise SystemExit("\n".join(found))
    print(f"[image] {len(listed['image'])} names, each in the image{', read just now' if arguments else ''}.")


if __name__ == "__main__":
    main(sys.argv[1:])
