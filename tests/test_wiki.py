# SPDX-License-Identifier: MIT
"""Unit tests for beonux-wiki content, search index, llms.txt, and Dusk/Porcelain tokens."""

from __future__ import annotations

import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestBeonuxWiki(unittest.TestCase):
    """Class `TestBeonuxWiki`."""
    def test_ssg_toml_and_cname(self) -> None:
        """Function `test_ssg_toml_and_cname`."""
        cfg = tomllib.loads((ROOT / "ssg.toml").read_text(encoding="utf-8"))
        self.assertEqual(cfg["base_url"], "https://wiki.beonux.com")
        self.assertEqual((ROOT / "CNAME").read_text(encoding="utf-8").strip(), "wiki.beonux.com")

    def test_all_eleven_handbook_pages_and_index_exist(self) -> None:
        """Function `test_all_eleven_handbook_pages_and_index_exist`."""
        expected = [
            "index.md",
            "404.md",
            "installation.md",
            "quickstart.md",
            "configuration.md",
            "apps.md",
            "hardware.md",
            "architecture.md",
            "ai-search.md",
            "security.md",
            "troubleshooting.md",
            "building.md",
            "changelog.md",
        ]
        for fname in expected:
            self.assertTrue((ROOT / "content" / fname).is_file(), f"Missing content/{fname}")
            self.assertTrue((ROOT / "content/fr" / fname).is_file(), f"Missing content/fr/{fname}")

    def test_search_index_and_llms_txt_generated(self) -> None:
        """Function `test_search_index_and_llms_txt_generated`."""
        for locale in ("en", "fr"):
            idx = json.loads((ROOT / f"assets/search-{locale}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(idx["pages"]), 11)
            self.assertGreater(len(idx["s"]), 30)
        llms = (ROOT / "assets/_root/llms.txt").read_text(encoding="utf-8")
        self.assertIn("Beonux Wiki", llms)
        self.assertIn("installation.md", llms)
        self.assertIn("ai-search.md", llms)

    def test_beonux_design_tokens_and_wallpapers(self) -> None:
        """Function `test_beonux_design_tokens_and_wallpapers`."""
        css = (ROOT / "_layouts/styles.css").read_text(encoding="utf-8")
        self.assertIn("--bg: #0d0d18;", css)
        self.assertIn("--bg: #f7f6f2;", css)
        self.assertIn("--beonux-wall: url('/images/wallpaper-dark.jpg');", css)
        self.assertIn("--beonux-wall: url('/images/wallpaper-light.jpg');", css)
        self.assertIn("body::before", css)
        favicon = (ROOT / "assets/marks/docs-favicon.svg").read_text(encoding="utf-8")
        self.assertNotIn("<circle", favicon)


if __name__ == "__main__":
    unittest.main()
