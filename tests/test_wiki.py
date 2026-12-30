# SPDX-License-Identifier: MIT
"""Unit tests for beonux-wiki content, search index, llms.txt, and Dusk/Porcelain tokens."""

from __future__ import annotations

import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestBeonuxWiki(unittest.TestCase):
    """The handbook has its pages, its address and its settings."""

    def test_the_site_and_its_domain_file_name_the_wiki_address(self) -> None:
        """The generator and the domain file agree on wiki.beonux.com."""
        cfg = tomllib.loads((ROOT / "ssg.toml").read_text(encoding="utf-8"))
        self.assertEqual(cfg["base_url"], "https://wiki.beonux.com")
        self.assertEqual((ROOT / "CNAME").read_text(encoding="utf-8").strip(), "wiki.beonux.com")

    def test_all_eleven_handbook_pages_and_index_exist(self) -> None:
        """In both languages."""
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

    def test_the_steps_name_only_files_that_the_release_has(self) -> None:
        """No page sends a reader to the old ISO, its scripts or its signature files."""
        for page in sorted((ROOT / "content").rglob("*.md")):
            text = page.read_text(encoding="utf-8")
            for old in (".iso", ".sha256", "verify-iso", "flash-usb", "beonux-iso", "beonux-calamares"):
                self.assertNotIn(old, text, page)
        for folder in ("content", "content/fr"):
            steps = (ROOT / folder / "installation.md").read_text(encoding="utf-8")
            for name in ("SHA256SUMS.asc", "beonux-release.pub", ".raw.zst"):
                self.assertIn(name, steps, folder)

    def test_the_search_index_and_the_agent_list_hold_every_page(self) -> None:
        """Search has all 11 pages in each language, and the list for agents names the guides."""
        for locale in ("en", "fr"):
            idx = json.loads((ROOT / f"assets/search-{locale}.json").read_text(encoding="utf-8"))
            self.assertEqual(len(idx["pages"]), 11)
            self.assertGreater(len(idx["s"]), 30)
        llms = (ROOT / "assets/_root/llms.txt").read_text(encoding="utf-8")
        self.assertIn("Beonux Wiki", llms)
        self.assertIn("installation.md", llms)
        self.assertIn("ai-search.md", llms)

    def test_the_styles_use_the_beonux_grounds_and_wallpapers(self) -> None:
        """Both grounds and both wallpapers are in the styles, and the small mark has no circle."""
        css = (ROOT / "_layouts/styles.css").read_text(encoding="utf-8")
        self.assertIn("--bg: #0d0d18;", css)
        self.assertIn("--bg: #f7f6f2;", css)
        self.assertIn("--beonux-wall: url('https://cloudcdn.pro/beonux/v1/images/wallpapers/beonux-fold-dark-1920-0.0.1.webp');", css)
        self.assertIn("--beonux-wall: url('https://cloudcdn.pro/beonux/v1/images/wallpapers/beonux-fold-light-1920-0.0.1.webp');", css)
        self.assertIn("body::before", css)
        favicon = (ROOT / "assets/marks/docs-favicon.svg").read_text(encoding="utf-8")
        self.assertNotIn("<circle", favicon)


if __name__ == "__main__":
    unittest.main()
