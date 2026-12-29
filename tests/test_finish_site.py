"""The names of headings, the addresses and the links inside the built site."""

import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

PROGRAM = Path(__file__).resolve().parents[1] / "tools/finish_site.py"
SPEC = importlib.util.spec_from_file_location("finish_site", PROGRAM)
tool = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tool)


class TestNameHeadings(unittest.TestCase):
    """How headings get their names."""

    def test_names(self) -> None:
        """A heading gets the name that search uses. A name that is there stays, and none is given twice."""
        page = tool.name_headings(
            '<h2>Où démarrer ?</h2><h3 class="x">A <b>B</b></h3><h2 id="own">C</h2><h2>A B</h2><h2>?</h2>'
        )
        self.assertEqual(
            page,
            '<h2 id="ou-demarrer">Où démarrer ?</h2><h3 class="x" id="a-b">A <b>B</b></h3><h2 id="own">C</h2><h2>A B</h2><h2>?</h2>',
        )

    def test_addresses(self) -> None:
        """Translations and site maps give the short address, and the page for lost visitors is not listed."""
        self.assertEqual(
            tool.tidy_page(
                '<link rel="alternate" hreflang="fr" href="https://x.org/fr/a/index.html"><a href="/b/index.html">'
            ),
            '<link rel="alternate" hreflang="fr" href="https://x.org/fr/a/"><a href="/b/index.html">',
        )
        one, lost = (
            "<url><loc>https://x.org/a/index.html</loc></url>",
            "\n<url>\n<loc>https://x.org/fr/404/</loc>\n</url>",
        )
        self.assertEqual(
            tool.tidy_map(one + lost + one),
            "<url><loc>https://x.org/a/</loc></url>" * 2,
        )

    def test_target(self) -> None:
        """A link is read from the page it is on."""
        self.assertEqual(tool.target("/fr/apps/", "#x"), ("/fr/apps", "x"))
        self.assertEqual(
            tool.target("/fr/apps/", "../security/?q=1#y"), ("/fr/security", "y")
        )
        self.assertEqual(tool.target("/fr/apps/", "/"), ("/", ""))


class TestSite(unittest.TestCase):
    """The program on a small site."""

    def run_on(self, body: str) -> tuple[int, str]:
        """Build a site of two pages and return the result and the words of the program."""
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            (site / "a").mkdir()
            (site / "sitemap.xml").write_text(
                "<url><loc>https://x.org/404/</loc></url>", encoding="utf-8"
            )
            (site / "llms.txt").write_text("x", encoding="utf-8")
            (site / "index.html").write_text(body, encoding="utf-8")
            (site / "a/index.html").write_text("<h2>One</h2>", encoding="utf-8")
            with (
                mock.patch.object(sys, "argv", ["x", folder]),
                contextlib.redirect_stdout(io.StringIO()) as words,
            ):
                return tool.main(), words.getvalue()

    def test_good_links(self) -> None:
        """Links to a page, a section, a file and another site pass."""
        links = '<a href="/a/#one"></a><a class="k" href="a/"></a><a href="llms.txt"></a><a href="https://x.org/#z"></a><a href="mailto:a@b.c"></a>'
        self.assertEqual(
            self.run_on(links),
            (0, "[links] 2 pages, 0 links inside the site lead nowhere\n"),
        )

    def test_broken_links(self) -> None:
        """A link to a missing section or page fails, and is named."""
        code, words = self.run_on('<a href="/a/#two"></a><a href="/b/"></a>')
        self.assertEqual(code, 1)
        self.assertIn("/: /a/#two leads to no section", words)
        self.assertIn("/: /b/ leads to no page", words)

    def test_no_site(self) -> None:
        """An empty folder is a fault, not a pass."""
        with (
            tempfile.TemporaryDirectory() as folder,
            mock.patch.object(sys, "argv", ["x", folder]),
        ):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(tool.main(), 1)

    def test_as_a_program(self) -> None:
        """Run by its name, it returns a fault for a folder without pages."""
        with tempfile.TemporaryDirectory() as folder:
            run = subprocess.run([sys.executable, PROGRAM, folder], capture_output=True, check=False)
        self.assertEqual(run.returncode, 1)


if __name__ == "__main__":
    unittest.main()
