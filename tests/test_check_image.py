"""Tests for the check that compares the pages with the source of the image."""

import contextlib
import io
import runpy
import sys
import unittest
from unittest import mock

from support import ROOT, folder, load, write

image = load("check_image")
LISTED = {
    "image": {"zstd": ["zram.conf", "algorithm = zstd"], "/etc/rules.conf": ["rules.conf", ""]},
    "elsewhere": {"names": ["beonux-wiki"]},
}
PAGE = "Rules are in `/etc/rules.conf`, and `beonux-wiki` is a project.\n"


class TestImage(unittest.TestCase):
    """Refuse a name that the image does not have."""

    def site(self, tuning="Memory uses `zstd`.", page=PAGE):
        """Make a handbook of two pages."""
        root = folder(self)
        write(root / "content/configuration.md", tuning)
        write(root / "content/fr/security.md", page)
        return root

    def test_a_handbook_whose_names_are_all_listed_passes(self):
        """Addresses, files of a person and the size of a picture are no claims about the image."""
        page = PAGE + "`@2x`, `~/.config/niri/config.kdl`, `https://x.org/usr/lib/a` and `beonux-v3_0.0.1.raw.zst`\n"
        self.assertEqual(list(image.page_faults(self.site(page=page), LISTED)), [])

    def test_a_volume_a_file_or_a_program_that_is_not_listed_is_named(self):
        """The handbook once named three volumes that no image had, and no check saw it."""
        page = PAGE + "| `@ai_models` |\n```bash\nsudo beonux-magic /usr/lib/none.conf\n```\n"
        found = "\n".join(image.page_faults(self.site(page=page), LISTED))
        for name in ("@ai_models", "beonux-magic", "/usr/lib/none.conf"):
            self.assertIn(f"content/fr/security.md: {name} is not in data/image.toml", found)

    def test_an_entry_that_the_start_menu_does_not_have_is_named(self):
        """The handbook once sent people with a dark screen to an entry of the old USB image."""
        found = list(image.page_faults(self.site(page=PAGE + "Choose **Beonux Live (Safe Graphics)**.\n"), LISTED))
        self.assertEqual(found, ["content/fr/security.md: Beonux Live (Safe Graphics) is not in data/image.toml"])

    def test_every_name_on_the_page_about_tuning_is_a_claim(self):
        """It once named a network queue and disk queues that the image does not set."""
        found = list(image.page_faults(self.site(tuning="`zstd` and `cake`"), LISTED))
        self.assertEqual(found, ["content/configuration.md: cake is not in data/image.toml"])

    def test_a_listed_name_that_no_page_uses_is_reported(self):
        """The list stays as short as the pages need."""
        self.assertEqual(list(image.page_faults(self.site(tuning=""), LISTED)), ["data/image.toml: no page names zstd"])

    def test_a_setting_that_left_the_image_is_found(self):
        """A file that is gone, and one that says something else."""
        core = folder(self)
        write(core / "zram.conf", "algorithm = lz4")
        self.assertEqual([fault.split(":")[0] for fault in image.image_faults(LISTED, core)], ["zstd", "/etc/rules.conf"])
        write(core / "zram.conf", "algorithm = zstd")
        write(core / "rules.conf", "")
        self.assertEqual(list(image.image_faults(LISTED, core)), [])

    def test_the_command_passes_on_our_pages_and_stops_on_another_image(self):
        """Without a folder it reads the list, and with one the image too."""
        said = io.StringIO()
        with contextlib.redirect_stdout(said), mock.patch.object(sys, "argv", ["check_image"]):
            runpy.run_path(str(ROOT / "scripts/check_image.py"), run_name="__main__")
        self.assertIn("names, each in the image.", said.getvalue())
        with self.assertRaisesRegex(SystemExit, "zstd: .* in beonux-core does not show"):
            image.main([str(folder(self))])


if __name__ == "__main__":
    unittest.main()
