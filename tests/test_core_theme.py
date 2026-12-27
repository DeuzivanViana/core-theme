"""Checks on palette.json, the generated files and the command line."""
import contextlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path

from core_theme.cli import ROOT, main
from core_theme.color import contrast
from core_theme.palette import BASE, Palette
from core_theme.targets import TARGETS

HEX = re.compile(r"#[0-9A-F]{6}")


def run(*args: str) -> int:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return main(list(args))


class PaletteTest(unittest.TestCase):
    def setUp(self):
        self.themes = Palette.load().themes

    def test_every_color_is_an_uppercase_hex(self):
        for theme in self.themes.values():
            for name, value in theme.colors.items():
                self.assertRegex(value, HEX, f"{theme.key}.{name}")

    def test_every_role_points_to_a_color(self):
        for theme in self.themes.values():
            used = [color for color, _ in theme.syntax.values()] + list(theme.brackets)
            for group in ("diagnostic", "git", "ui"):
                used += theme.roles[group].values()
            self.assertEqual([c for c in used if c not in theme.colors], [], theme.key)

    def test_variant_inherits_what_it_does_not_change(self):
        base, black = self.themes[BASE], self.themes["black"]
        self.assertEqual(black.color("bg"), "#000000")
        self.assertEqual(black.color("cyan"), base.color("cyan"))

    def test_abyss_family_is_readable(self):
        family = [t for t in self.themes.values() if t.family == "abyss"]
        self.assertEqual(len(family), 6)
        for theme in family:
            self.assertTrue(theme.plain, theme.key)
            for role in theme.syntax:
                self.assertGreaterEqual(contrast(theme.role(role), theme.color("bg")), 4.5, f"{theme.key}.{role}")


class GeneratedFilesTest(unittest.TestCase):
    def test_up_to_date(self):
        self.assertEqual(run("check"), 0, "run `python3 -m core_theme build`")

    def test_no_leftover_theme_files(self):
        palette = Palette.load()
        expected = {ROOT / path for render in TARGETS.values() for path in render(palette, list(palette.themes.values()))}
        found = {f for f in (ROOT / "ports").rglob(f"{palette.slug}*") if f.is_file() and f.suffix != ".vsix"}
        self.assertEqual(found - expected, set())

    def test_vscode_manifest_lists_every_theme(self):
        extension = ROOT / "ports" / "vscode"
        listed = json.loads((extension / "package.json").read_text())["contributes"]["themes"]
        self.assertEqual(len(listed), len(Palette.load().themes))
        for entry in listed:
            self.assertEqual(json.loads((extension / entry["path"]).read_text())["name"], entry["label"])

    def test_plain_themes_have_no_italics_in_code(self):
        theme = json.loads((ROOT / "ports/vscode/themes/core-theme-ir-frost.json").read_text())
        italic = [t["name"] for t in theme["tokenColors"] if "italic" in t["settings"].get("fontStyle", "")]
        self.assertEqual(italic, ["Markdown: italic", "Markdown: bold italic"])


class CliTest(unittest.TestCase):
    def test_partial_build(self):
        with tempfile.TemporaryDirectory() as folder:
            run("build", "--out", folder, "--target", "kitty,neovim", "--theme", "sakura")
            written = {str(f.relative_to(folder)) for f in Path(folder).rglob("*") if f.is_file()}
            self.assertEqual(written, {"ports/kitty/core-theme-sakura.conf", "ports/neovim/lua/core-theme/palette.lua"})
            lua = Path(folder, "ports/neovim/lua/core-theme/palette.lua").read_text()
            self.assertIn("sakura = {", lua)
            self.assertNotIn("onyx = {", lua)

    def test_partial_build_never_overwrites_the_repository(self):
        with self.assertRaises(SystemExit):
            run("build", "--theme", "sakura")

    def test_unknown_names_are_rejected(self):
        with self.assertRaises(SystemExit):
            run("build", "--target", "emacs")


if __name__ == "__main__":
    unittest.main()
