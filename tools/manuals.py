#!/usr/bin/env python3
"""Make a page of the handbook from the manual of each of our own apps and parts.

The manual lives in the repository of its program, as docs/USER-MANUAL.md. `data/manuals/` holds a copy, word for
word, and `data/manuals.toml` says from which commit it comes and which number Git gives the file.

A manual may describe what no finished Beonux has shown yet. Its repository puts `<!-- not yet -->` on such a line, or
on the heading of such a section. The copy leaves that out until the mark is gone there.

    python3 tools/manuals.py                     # write content/manuals and content/fr/manuals, as every build does
    python3 tools/manuals.py ask                 # ask GitHub whether a manual is newer, gone, or on no branch
    python3 tools/manuals.py take NAME COMMIT    # take the manual of that commit

Standard library only.
"""

import hashlib
import json
import os
import re
import sys
import tomllib
import urllib.error
import urllib.request
from pathlib import Path
from posixpath import normpath

ROOT = Path(__file__).resolve().parents[1]
PLACE = "docs/USER-MANUAL.md"
ASK = "https://api.github.com/repos/beonux/beonux-{}/{}"
LATER = "<!-- not yet -->"
COMMENT = re.compile(r"\A(?:<!--.*?-->\s*)+", re.DOTALL)
TITLE = re.compile(r"\A\s*# .+\n+")
FENCE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)
RELATIVE = re.compile(r"(\]\()(?![a-z]+:|#|/)([^)\s]+)")
# The languages of the handbook: the folder, and the words around each manual.
WORDS = {
    "en": {
        "title": "{}: manual | Beonux Wiki",
        "about": "{} Read the manual in the handbook of Beonux, the free desktop built on Linux.",
        "edit": "See this manual on GitHub",
        "all": "Manuals",
        "lead": "One page for each app and part that we make.",
        "note": "",
    },
    "fr": {
        "title": "{} : mode d’emploi | Beonux Wiki",
        "about": "{} Mode d’emploi du guide de Beonux, un bureau gratuit bâti sur Linux.",
        "edit": "Voir ce mode d’emploi sur GitHub",
        "all": "Modes d’emploi",
        "lead": "Une page pour chaque app et chaque composant que nous faisons.",
        "note": "Ce mode d’emploi est en anglais.",
    },
}


def number(content):
    """The number that Git gives to a file with this content."""
    return hashlib.sha1(b"blob %d\0" % len(content) + content, usedforsecurity=False).hexdigest()


def shown(text):
    """The manual without what carries the mark: a line, or a section whose heading has it."""
    kept, hidden, code = [], False, False
    for line in text.splitlines(keepends=True):
        code ^= line.startswith("```")
        if not code and line.startswith("## "):
            hidden = LATER in line
        if not hidden and LATER not in line:
            kept.append(line)
    return "".join(kept)


def slug(heading):
    """The address of a heading on its page."""
    return re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")


def body_of(name, commit, text):
    """The manual without its licence note and title, with links that also work away from its repository."""
    text = TITLE.sub("", COMMENT.sub("", text))
    home = f"https://github.com/beonux/beonux-{name}/blob/{commit}/"
    return RELATIVE.sub(lambda link: link[1] + home + normpath("docs/" + link[2]), text)


def headings(body):
    """The large headings, outside of code."""
    return [re.sub(r"[`*]", "", line) for line in re.findall(r"^## (.+)$", FENCE.sub("", body), re.MULTILINE)]


def frame(root, folder):
    """The words that every page of one language repeats, up to its own title."""
    lines = (root / folder / "manuals.md").read_text(encoding="utf-8").split("---\n", 2)[1].splitlines()
    return lines[: next(at for at, line in enumerate(lines) if line.startswith("title: "))]


def short(title):
    """The title without the name of the site, where a search would cut it off after 60 letters."""
    return title if len(title) <= 60 else title.removesuffix(" | Beonux Wiki")


def page(root, language, name, manual, around):
    """One page: the frame, what is its own, and the manual."""
    words, (headline, lead) = WORDS[language], manual[language]
    path = "/" if language == "en" else "/fr/"
    body = body_of(name, manual["commit"], (root / f"data/manuals/{name}.md").read_text(encoding="utf-8"))
    own = {
        "title": short(words["title"].format(headline)),
        "description": words["about"].format(lead),
        "translation_key": f"manual-{name}",
        "headline": headline,
        "lead": lead,
        "crumb": headline,
        "group_label": words["all"],
        "md_url": f"{path}manuals/{name}.md",
        "edit_href": f"https://github.com/beonux/beonux-{name}/blob/{manual['commit']}/{PLACE}",
        "label_edit": words["edit"],
        "issues_href": f"https://github.com/beonux/beonux-{name}/issues",
        "prev_href": f"{path}manuals/",
        "prev_label": words["all"],
        "schema": "page",
        "changefreq": "weekly",
        "layout": "doc",
    }
    if words["note"]:
        own |= {"note": words["note"], "prose_lang": ' lang="en"'}
    for at, heading in enumerate(headings(body), 1):
        own |= {f"toc_{at}": heading, f"toc_{at}_id": slug(heading)}
    kept = [line for line in around if line.partition(": ")[0] not in own]
    return "\n".join(["---", *kept, *(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in own.items()), "---", "", body])


def write(root):
    """Write every page again, and stop on a copy that is not the file it says."""
    listed = tomllib.loads((root / "data/manuals.toml").read_text(encoding="utf-8"))["manuals"]
    copies = {path.stem for path in (root / "data/manuals").glob("*.md")}
    faults = [f"data/manuals: {name}.md and data/manuals.toml do not go together" for name in sorted(copies ^ set(listed))]
    for name in sorted(copies & set(listed)):
        if number((root / f"data/manuals/{name}.md").read_bytes()) != listed[name].get("copy", listed[name]["file"]):
            faults.append(f"data/manuals/{name}.md was changed here. Change it in its own repository, and take it again")
    if faults:
        raise SystemExit("\n".join(faults))
    for language, folder in (("en", "content"), ("fr", "content/fr")):
        around, pages = frame(root, folder), root / folder / "manuals"
        pages.mkdir(exist_ok=True)
        for old in set(pages.glob("*.md")) - {pages / f"{name}.md" for name in listed}:
            old.unlink()
        for name, manual in listed.items():
            (pages / f"{name}.md").write_text(page(root, language, name, manual, around), encoding="utf-8")
    print(f"[manuals] {len(listed)} manuals, each word for word from its repository.")


def fetch(name, rest, kind="application/vnd.github+json"):
    """Ask GitHub about one repository."""
    asking = {"Accept": kind, "User-Agent": "beonux-wiki"}
    if token := os.environ.get("GITHUB_TOKEN"):
        asking["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(ASK.format(name, rest), headers=asking)
    with urllib.request.urlopen(request, timeout=20) as answer:  # noqa: S310 - the address begins with https
        return answer.read()


def news_of(name, manual, branch):
    """What is no longer true about one manual."""
    branch = manual.get("branch", branch)
    try:
        between = json.loads(fetch(name, f"compare/{manual['commit']}...{branch}"))["status"]
        if between not in {"ahead", "identical"}:
            return f"{name}: the commit is not on {branch} any more"
        there = json.loads(fetch(name, f"contents/{PLACE}?ref={branch}"))["sha"]
    except urllib.error.HTTPError as fault:
        return f"{name}: GitHub answers {fault.code} for its manual on {branch}"
    return "" if there == manual["file"] else f"{name}: a newer manual is on {branch}"


def lost_links(root, name, commit):
    """The files that a manual names and its repository does not have at that commit."""
    tree = json.loads(fetch(name, f"git/trees/{commit}?recursive=1"))["tree"]
    links = RELATIVE.findall(FENCE.sub("", (root / f"data/manuals/{name}.md").read_text(encoding="utf-8")))
    named = {normpath("docs/" + link.partition("#")[0]) for _, link in links}
    return [f"{name}: the manual links to {path}, which is not there" for path in sorted(named - {entry["path"] for entry in tree})]


def ask(root):
    """Name every manual that is no longer the one of its repository, and every link in one that leads nowhere."""
    listed = tomllib.loads((root / "data/manuals.toml").read_text(encoding="utf-8"))
    news = [line for name, manual in listed["manuals"].items() if (line := news_of(name, manual, listed["branch"]))]
    news += [line for name, manual in listed["manuals"].items() for line in lost_links(root, name, manual["commit"])]
    if news:
        raise SystemExit("\n".join(news))
    print(f"[manuals] {len(listed['manuals'])} manuals are the newest ones.")


def take(root, name, commit):
    """Take the manual of one commit, and note where it comes from."""
    content = fetch(name, f"contents/{PLACE}?ref={commit}", "application/vnd.github.raw")
    full = json.loads(fetch(name, f"commits/{commit}"))["sha"]
    listing = root / "data/manuals.toml"
    before, mark, after = listing.read_text(encoding="utf-8").partition(f"[manuals.{name}]\n")
    if not mark:
        raise SystemExit(f"{name} is not in data/manuals.toml. Add it there with its English and French names first")
    after = re.sub(r'^commit = ".*"$', f'commit = "{full}"', after, count=1, flags=re.MULTILINE)
    copy = shown(content.decode()).encode()
    numbers = f'file = "{number(content)}"\n' + f'copy = "{number(copy)}"\n' * (copy != content)
    after = re.sub(r'^file = ".*"\n(copy = ".*"\n)?', numbers, after, count=1, flags=re.MULTILINE)
    (root / f"data/manuals/{name}.md").write_bytes(copy)
    listing.write_text(before + mark + after, encoding="utf-8")
    print(f"[manuals] {name} is the one of {full[:7]} now.")


if __name__ == "__main__":
    {"write": write, "ask": ask, "take": take}[(sys.argv[1:2] or ["write"])[0]](ROOT, *sys.argv[2:])
