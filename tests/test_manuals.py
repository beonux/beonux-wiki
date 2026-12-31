"""The manuals of our own programs stand in the handbook word for word, and an old one is found."""

import contextlib
import importlib.util
import io
import json
import re
import runpy
import sys
import tempfile
import tomllib
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("manuals", ROOT / "tools/manuals.py")
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)

MANUAL = """<!-- SPDX-FileCopyrightText: 2026 Somebody -->
<!-- SPDX-License-Identifier: MIT -->

# beonux-kettle: user manual

Fill it. See [the rules](../SECURITY.md), [how](HOW.md), [us](https://beonux.com/) and [below](#start-it).

## Start it

```sh
## no heading
```

## Use `boil`
"""
COMMIT, NEWER = "a" * 40, "b" * 40
LIST = f"""branch = "night"

[manuals.kettle]
commit = "{COMMIT}"
file = "{tool.number(MANUAL.encode())}"
en = ["Kettle", "Boils water."]
fr = ["Bouilloire", "Fait bouillir l’eau."]
"""
FRAME = '---\nlanguage: "{}"\nlabel_edit: "Edit"\ntitle: "Manuals"\n---\nText.\n'


TREE = {"tree": [{"path": "SECURITY.md"}, {"path": "docs/HOW.md"}]}


class TestManuals(unittest.TestCase):
    """Each test works on a small handbook with one manual."""

    def setUp(self) -> None:
        """Write that handbook."""
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for name, text in {
            "data/manuals.toml": LIST,
            "data/manuals/kettle.md": MANUAL,
            "content/manuals.md": FRAME.format("en"),
            "content/fr/manuals.md": FRAME.format("fr"),
            "content/manuals/old.md": "An app that is gone.",
        }.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.said = self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def answers(self, **given: object) -> None:
        """Let GitHub answer what a test wants, by the first word of the question."""

        def answer(_name: str, rest: str, *_kind: str) -> bytes:
            """Look the answer up."""
            found = given[rest.split("/")[0]]
            if isinstance(found, int):
                raise urllib.error.HTTPError("", found, "", None, None)
            return found if isinstance(found, bytes) else json.dumps(found).encode()

        self.enterContext(mock.patch.object(tool, "fetch", answer))

    def test_a_manual_keeps_its_words_and_gets_a_frame_in_each_language(self) -> None:
        """Only the licence note and the title go, and a link leads to its own repository."""
        tool.write(self.root)
        self.assertFalse((self.root / "content/manuals/old.md").exists())
        home = f"https://github.com/beonux/beonux-kettle/blob/{COMMIT}"
        first = (
            f"\nFill it. See [the rules]({home}/SECURITY.md), [how]({home}/docs/HOW.md), [us](https://beonux.com/) and [below](#start-it)."
        )
        for folder, title in (("content", "Kettle: manual"), ("content/fr", "Bouilloire : mode d’emploi")):
            with self.subTest(folder=folder):
                _, head, body = (self.root / folder / "manuals/kettle.md").read_text(encoding="utf-8").split("---\n", 2)
                meta = {key: json.loads(value) for key, _, value in (line.partition(": ") for line in head.splitlines())}
                self.assertEqual(meta["title"], f"{title} | Beonux Wiki")
                self.assertEqual([meta["toc_1_id"], meta["toc_2"], meta["toc_2_id"]], ["start-it", "Use boil", "use-boil"])
                self.assertNotIn("toc_3", meta)
                self.assertEqual("prose_lang" in meta, folder == "content/fr")
                self.assertEqual(head.count("label_edit"), 1)
                self.assertTrue(body.startswith(first), body)
                self.assertIn("## no heading", body)

    def test_a_copy_that_was_changed_here_stops_the_build(self) -> None:
        """So does a copy that the list does not name."""
        (self.root / "data/manuals/kettle.md").write_text("Other words.", encoding="utf-8")
        (self.root / "data/manuals/pan.md").write_text("A pan.", encoding="utf-8")
        with self.assertRaisesRegex(SystemExit, r"(?s)pan.md and data/manuals.toml do not go together.*kettle.md was changed here"):
            tool.write(self.root)

    def test_a_manual_that_is_the_newest_one_passes(self) -> None:
        """The branch went on, and the file is still the same."""
        self.answers(compare={"status": "ahead"}, contents={"sha": tool.number(MANUAL.encode())}, git=TREE)
        tool.ask(self.root)
        self.assertIn("1 manuals are the newest ones", self.said.getvalue())

    def test_a_link_in_a_manual_that_leads_nowhere_is_named(self) -> None:
        """The file is looked for in the repository of the manual, at its commit."""
        self.answers(compare={"status": "ahead"}, contents={"sha": tool.number(MANUAL.encode())}, git={"tree": TREE["tree"][:1]})
        with self.assertRaisesRegex(SystemExit, r"^kettle: the manual links to docs/HOW.md, which is not there$"):
            tool.ask(self.root)

    def test_an_old_or_lost_manual_is_named(self) -> None:
        """A newer file, a commit that is on no branch, and a file that is gone are three different faults."""
        for given, words in (
            ({"compare": {"status": "ahead"}, "contents": {"sha": "c" * 40}}, "kettle: a newer manual is on night"),
            ({"compare": {"status": "diverged"}}, "kettle: the commit is not on night any more"),
            ({"compare": {"status": "identical"}, "contents": 404}, "kettle: GitHub answers 404"),
        ):
            with self.subTest(words=words):
                self.answers(git=TREE, **given)
                with self.assertRaisesRegex(SystemExit, words):
                    tool.ask(self.root)

    def test_a_newer_manual_is_taken_with_its_numbers(self) -> None:
        """Afterwards the build passes with the new words."""
        self.answers(contents=MANUAL.replace("Fill", "Empty").encode(), commits={"sha": NEWER})
        tool.take(self.root, "kettle", "bbbbbbb")
        tool.write(self.root)
        page = (self.root / "content/manuals/kettle.md").read_text(encoding="utf-8")
        self.assertIn("\nEmpty it.", page)
        self.assertIn(NEWER, page)
        with self.assertRaisesRegex(SystemExit, "pan is not in data/manuals.toml"):
            tool.take(self.root, "pan", "bbbbbbb")

    def test_what_is_not_yet_in_beonux_stays_out(self) -> None:
        """The mark hides its line, or its whole section, with code that looks like a heading. Nothing of it is kept here."""
        secret = "## Whistle <!-- not yet -->\n\n```sh\n## loud\n```\n\nIt whistles.\n\n"
        row = "| Whistle <!-- not yet --> | loud |\n"
        text = MANUAL.replace("## Use", f"{secret}{row}## Use")
        self.answers(contents=text.encode(), commits=json.dumps({"sha": NEWER}).encode())
        tool.take(self.root, "kettle", "main")
        self.assertEqual(
            (self.root / "data/manuals/kettle.md").read_text(encoding="utf-8"), MANUAL.replace("## Use", f"{row}## Use").replace(row, "")
        )
        kettle = tomllib.loads((self.root / "data/manuals.toml").read_text(encoding="utf-8"))["manuals"]["kettle"]
        self.assertEqual((kettle["file"], kettle["copy"]), (tool.number(text.encode()), tool.number(MANUAL.encode())))
        tool.write(self.root)
        self.answers(contents=MANUAL.encode(), commits=json.dumps({"sha": NEWER}).encode())
        tool.take(self.root, "kettle", "main")
        self.assertNotIn("copy", (self.root / "data/manuals.toml").read_text(encoding="utf-8"))

    def test_a_question_to_github_is_signed_only_in_ci(self) -> None:
        """Elsewhere GitHub answers too, only less often."""
        for given, sent in (("made-up", "Bearer made-up"), ("", None)):
            with self.subTest(sent=sent), mock.patch.dict(tool.os.environ, {"GITHUB_TOKEN": given}):
                with mock.patch.object(tool.urllib.request, "urlopen", return_value=io.BytesIO(b"{}")) as asked:
                    self.assertEqual(tool.fetch("kettle", "commits/a"), b"{}")
                request = asked.call_args.args[0]
                self.assertEqual(request.full_url, "https://api.github.com/repos/beonux/beonux-kettle/commits/a")
                self.assertEqual(request.get_header("Authorization"), sent)

    def test_a_search_shows_every_title_and_description_whole(self) -> None:
        """Up to 60 letters for a title, and 110 to 160 for what stands below it."""
        for page in sorted((ROOT / "content").rglob("*.md")):
            text = page.read_text(encoding="utf-8")
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertLessEqual(len(re.search(r'^title: "(.*)"$', text, re.MULTILINE)[1]), 60)
                if page.name != "404.md":
                    self.assertIn(len(re.search(r'^description: "(.*)"$', text, re.MULTILINE)[1]), range(110, 161))

    def test_every_manual_stands_in_the_overview_of_both_languages(self) -> None:
        """A manual that nobody can find is not there, and the overview says what the page says."""
        with mock.patch.object(sys, "argv", ["manuals.py"]):
            runpy.run_path(str(ROOT / "tools/manuals.py"), run_name="__main__")
        listed = tomllib.loads((ROOT / "data/manuals.toml").read_text(encoding="utf-8"))["manuals"]
        for language, folder in (("en", ""), ("fr", "fr/")):
            text = (ROOT / f"content/{folder}manuals.md").read_text(encoding="utf-8")
            shown = re.findall(r"^- \[(.+)\]\(/(?:fr/)?manuals/(\w+)/\)\. (.+)$", text, re.MULTILINE)
            self.assertEqual({name: [title, lead] for title, name, lead in shown}, {name: listed[name][language] for name in listed})


if __name__ == "__main__":
    unittest.main()
