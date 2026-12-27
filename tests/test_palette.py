"""Loading, inheritance and validation of the palette files."""
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from core_theme.color import contrast
from core_theme.palette import PALETTES, Palette, PaletteError, read

BASE_DATA = read(PALETTES / "base.json")
FAMILIES = {path.stem: read(path) for path in PALETTES.glob("*.json") if path.stem != "base"}


class ThemesTest(unittest.TestCase):
    def setUp(self):
        self.palette = Palette.load()

    def test_base_theme_comes_first(self):
        self.assertIs(next(iter(self.palette.themes.values())), self.palette.base)

    def test_families_follow_their_order(self):
        self.assertEqual([f.key for f in self.palette.families],
                         ["black", "tinted", "black-palettes", "ir", "blood", "abyss"])

    def test_theme_inherits_what_it_does_not_change(self):
        black = self.palette.themes["black"]
        self.assertEqual(black.color("bg"), "#000000")
        self.assertEqual(black.color("cyan"), self.palette.base.color("cyan"))

    def test_family_roles_extend_the_base_roles(self):
        blood = self.palette.themes["blood"]
        self.assertEqual(blood.role("keyword"), "#DC1F3A")
        self.assertEqual(blood.roles["diagnostic"]["hint"], "steel")
        self.assertEqual(blood.roles["diagnostic"]["warn"], self.palette.base.roles["diagnostic"]["warn"])

    def test_abyss_family_is_readable(self):
        for theme in self.palette.themes.values():
            if theme.family and theme.family.key == "abyss":
                for role in theme.syntax:
                    self.assertGreaterEqual(contrast(theme.role(role), theme.color("bg")), 4.5, f"{theme.key}.{role}")


class ValidationTest(unittest.TestCase):
    """Each test breaks a copy of the real palettes and expects a message that says what and where."""

    def setUp(self):
        self.base = copy.deepcopy(BASE_DATA)
        self.families = copy.deepcopy(FAMILIES)
        self.blood = self.families["blood"]

    def assert_rejected(self, *messages: str):
        with self.assertRaises(PaletteError) as caught:
            Palette(self.base, self.families)
        for message in messages:
            self.assertIn(message, str(caught.exception))

    def test_color_that_is_not_an_uppercase_hex(self):
        for value in ("#nothex", "#dc1f3a", "#FFF", 0):
            with self.subTest(value=value):
                self.blood["themes"]["blood-moon"]["colors"]["bg"] = value
                self.assert_rejected("blood.json > blood-moon: color `bg` must look like")

    def test_misspelled_color(self):
        self.blood["themes"]["blood"]["colors"]["bgg"] = "#000000"
        self.assert_rejected("blood.json > blood: color `bgg` is not in base.json and no role uses it")

    def test_misspelled_setting(self):
        self.blood["plian"] = True
        self.assert_rejected("blood.json: unknown key `plian`")

    def test_missing_setting(self):
        del self.blood["title"]
        self.assert_rejected("blood.json: missing `title`")

    def test_setting_of_the_wrong_type(self):
        self.blood["order"] = "5"
        self.assert_rejected("blood.json: `order` must be of type int")

    def test_role_color_that_one_theme_lacks(self):
        del self.blood["themes"]["blood-clot"]["colors"]["blood_func"]
        self.assert_rejected("blood.json > blood-clot: `syntax.function` uses the unknown color `blood_func`")

    def test_unknown_role(self):
        self.blood["roles"]["syntax"]["keywrod"] = ["red", ""]
        self.assert_rejected("blood.json: unknown role `syntax.keywrod`")

    def test_malformed_role(self):
        for value in ("red", ["red"], ["red", "itallic"]):
            with self.subTest(value=value):
                self.blood["roles"]["syntax"]["keyword"] = value
                self.assert_rejected("blood.json: role `syntax.keyword` must be")

    def test_base_role_without_a_color(self):
        self.base["roles"]["git"]["added"] = "grean"
        self.assert_rejected("base.json: role `git.added` uses the unknown color `grean`")

    def test_brackets_need_three_colors(self):
        self.blood["brackets"] = ["red"]
        self.assert_rejected("blood.json: `brackets` must list 3 color names")

    def test_repeated_order(self):
        self.families["abyss"]["order"] = self.blood["order"]
        self.assert_rejected("`order` 5 is already used by")

    def test_theme_in_two_families(self):
        self.families["abyss"]["themes"]["blood"] = self.families["abyss"]["themes"]["abyss"]
        self.assert_rejected("theme `blood` already exists in")

    def test_base_theme_name_is_reserved(self):
        self.blood["themes"]["default"] = self.blood["themes"]["blood"]
        self.assert_rejected("theme `default` already exists in base.json")

    def test_every_problem_is_reported_at_once(self):
        self.blood["plian"] = True
        del self.families["abyss"]["title"]
        self.assert_rejected("blood.json: unknown key `plian`", "abyss.json: missing `title`")


class FilesTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        shutil.copy(PALETTES / "base.json", self.folder)

    def write(self, text: str):
        (self.folder / "new.json").write_text(text, encoding="utf-8")

    def test_new_file_is_a_new_family(self):
        self.write(json.dumps({"order": 1, "title": "New", "description": "",
                               "themes": {"new": {"label": "New", "colors": {"bg": "#010101"}}}}))
        self.assertEqual(Palette.load(self.folder).themes["new"].label, "Core New")

    def test_invalid_json_names_the_file(self):
        self.write("{")
        with self.assertRaisesRegex(PaletteError, r"^new\.json: "):
            Palette.load(self.folder)

    def test_repeated_key_is_rejected(self):
        self.write('{"order": 1, "order": 2}')
        with self.assertRaisesRegex(PaletteError, r"new\.json: `order` appears twice"):
            Palette.load(self.folder)

    def test_missing_base(self):
        (self.folder / "base.json").unlink()
        with self.assertRaisesRegex(PaletteError, r"base\.json: file not found"):
            Palette.load(self.folder)


if __name__ == "__main__":
    unittest.main()
