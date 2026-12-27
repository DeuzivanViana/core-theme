"""The command line."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from core_theme.cli import main
from core_theme.palette import Palette, PaletteError
from core_theme.targets import TARGETS


def run(*args: str) -> tuple[int, str]:
    """Exit code and everything printed."""
    output = io.StringIO()
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
        return main(list(args)), output.getvalue()


class CliTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_repository_is_up_to_date(self):
        code, output = run("check")
        self.assertEqual(code, 0, output)

    def written(self) -> set[str]:
        return {f.relative_to(self.folder).as_posix() for f in self.folder.rglob("*") if f.is_file()}

    def test_check_reports_stale_missing_and_leftover_files(self):
        run("docs", "--root", str(self.folder))
        self.assertEqual(run("check", "--root", str(self.folder))[0], 0)
        previews = self.folder / "docs" / "previews"
        (previews / "core.svg").write_text("changed")
        (previews / "blood.svg").unlink()
        (previews / "removed.svg").touch()
        code, output = run("check", "--root", str(self.folder))
        self.assertEqual(code, 1)
        self.assertIn("out of date: docs/previews/core.svg\n", output)
        self.assertIn("out of date: docs/previews/blood.svg\n", output)
        self.assertIn("leftover: docs/previews/removed.svg\n", output)

    def test_build_everything(self):
        run("build", "--out", str(self.folder))
        self.assertEqual({path.split("/")[0] for path in self.written()}, set(TARGETS))
        self.assertEqual(len(list((self.folder / "kitty").iterdir())), len(Palette.load().themes))

    def test_build_one_theme(self):
        run("build", "--out", str(self.folder), "--target", "kitty,neovim", "--theme", "sakura")
        self.assertEqual(self.written(), {"kitty/core-theme-sakura.conf", "neovim/lua/core-theme/palette.lua"})
        lua = (self.folder / "neovim/lua/core-theme/palette.lua").read_text(encoding="utf-8")
        self.assertIn("sakura = {", lua)
        self.assertNotIn("onyx = {", lua)

    def test_build_one_family(self):
        run("build", "--out", str(self.folder), "--target", "kitty", "--family", "blood")
        self.assertEqual(self.written(), {f"kitty/core-theme-{name}.conf" for name in (
            "blood", "blood-black", "blood-arterial", "blood-clot", "blood-bone", "blood-moon")})

    def test_themes_and_families_add_up(self):
        run("build", "--out", str(self.folder), "--target", "kitty", "--family", "black", "--theme", "default,sakura")
        self.assertEqual(self.written(), {
            "kitty/core-theme.conf", "kitty/core-theme-black.conf", "kitty/core-theme-sakura.conf"})

    def test_the_default_folder_only_keeps_the_last_build(self):
        with mock.patch("core_theme.cli.OUT", self.folder.resolve()):
            run("build", "--target", "kitty", "--theme", "sakura")
            run("build", "--target", "kitty", "--theme", "onyx")
        self.assertEqual(self.written(), {"kitty/core-theme-onyx.conf"})

    def test_a_chosen_folder_keeps_the_files_of_the_user(self):
        (self.folder / "kitty").mkdir()
        (self.folder / "kitty" / "kitty.conf").touch()
        run("build", "--out", str(self.folder), "--target", "kitty", "--theme", "onyx")
        self.assertEqual(self.written(), {"kitty/kitty.conf", "kitty/core-theme-onyx.conf"})

    def test_unknown_names_are_rejected(self):
        for option in ("--target", "--theme", "--family"):
            for value in ("emacs", ","):
                with self.subTest(option=option, value=value), self.assertRaises(SystemExit):
                    run("build", "--out", str(self.folder), option, value)

    def test_invalid_palette_is_a_message_not_a_traceback(self):
        with mock.patch.object(Palette, "load", side_effect=PaletteError("blood.json: missing `title`")):
            code, output = run("build")
        self.assertEqual(code, 1)
        self.assertIn("blood.json: missing `title`", output)


if __name__ == "__main__":
    unittest.main()
