"""Content of the generated files."""
import json
import unittest

from core_theme.cli import ROOT
from core_theme.palette import PALETTES, Palette, read
from core_theme.targets import docs, preview, vscode


class VSCodeTest(unittest.TestCase):
    def setUp(self):
        self.palette = Palette.load()
        self.files = vscode.render(self.palette, list(self.palette.themes.values()))
        self.manifest = json.loads(self.files["vscode/package.json"])

    def test_manifest_lists_every_theme(self):
        listed = self.manifest["contributes"]["themes"]
        self.assertEqual(len(listed), len(self.palette.themes))
        for entry in listed:
            theme = json.loads(self.files[f"vscode/{entry['path'].removeprefix('./')}"])
            self.assertEqual(theme["name"], entry["label"])

    def test_manifest_description_counts_the_themes(self):
        self.assertIn(f"{len(self.palette.themes)} dark themes", self.manifest["description"])

    def test_partial_build_is_a_complete_extension(self):
        files = vscode.render(self.palette, [self.palette.themes["sakura"]])
        self.assertEqual(set(files), {"vscode/package.json", "vscode/themes/core-theme-sakura.json", "vscode/README.md",
                                      "vscode/CHANGELOG.md", "vscode/LICENSE", "vscode/icon.png"})
        manifest = json.loads(files["vscode/package.json"])
        self.assertEqual([t["label"] for t in manifest["contributes"]["themes"]], ["Core Sakura"])
        self.assertEqual(manifest["description"], "Dark themes: Core Sakura.")

    def test_changelog_has_the_current_version(self):
        self.assertIn(f"## {self.manifest['version']}\n", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_plain_themes_have_no_italics_in_code(self):
        theme = json.loads(self.files["vscode/themes/core-theme-ir-frost.json"])
        italic = [t["name"] for t in theme["tokenColors"] if "italic" in t["settings"].get("fontStyle", "")]
        self.assertEqual(italic, ["Markdown: italic", "Markdown: bold italic"])


class NewFamilyTest(unittest.TestCase):
    def test_docs_and_previews_need_no_registration(self):
        family = {"order": 1, "title": "New family", "description": "Some text.",
                  "themes": {"new": {"label": "New", "colors": {"bg": "#010101"}}}}
        palette = Palette(read(PALETTES / "base.json"), {"fresh": family})
        themes = list(palette.themes.values())
        page = docs.render(palette, themes)["docs/PALETTE.md"]
        self.assertIn("## New family\n\nSome text.\n", page)
        self.assertIn("| Core New | `new` | `#010101` |", page)
        self.assertIn("Core New", preview.render(palette, themes)["docs/previews/fresh.svg"])


class ReadmeTest(unittest.TestCase):
    def test_readmes_have_every_theme(self):
        palette = Palette.load()
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        extension = (ROOT / "core_theme/targets/vscode/extension/README.md").read_text(encoding="utf-8")
        for text in (readme, extension):
            self.assertIn(f"{len(palette.themes)} dark themes", text)
        self.assertEqual([t.label for t in palette.themes.values() if f"**{t.label}**" not in readme], [])


if __name__ == "__main__":
    unittest.main()
