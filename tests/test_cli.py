"""The command line."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from core_theme.cli import main
from core_theme.palette import Palette, PaletteError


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

    def test_check_reports_stale_missing_and_leftover_files(self):
        run("build", "--out", str(self.folder))
        self.assertEqual(run("check", "--root", str(self.folder))[0], 0)
        kitty = self.folder / "ports" / "kitty"
        (kitty / "core-theme.conf").write_text("changed")
        (kitty / "core-theme-black.conf").unlink()
        (kitty / "core-theme-removed.conf").touch()
        code, output = run("check", "--root", str(self.folder))
        self.assertEqual(code, 1)
        self.assertIn("out of date: ports/kitty/core-theme.conf\n", output)
        self.assertIn("out of date: ports/kitty/core-theme-black.conf\n", output)
        self.assertIn("leftover: ports/kitty/core-theme-removed.conf\n", output)

    def test_partial_build(self):
        run("build", "--out", str(self.folder), "--target", "kitty,neovim", "--theme", "sakura")
        written = {f.relative_to(self.folder).as_posix() for f in self.folder.rglob("*") if f.is_file()}
        self.assertEqual(written, {"ports/kitty/core-theme-sakura.conf", "ports/neovim/lua/core-theme/palette.lua"})
        lua = (self.folder / "ports/neovim/lua/core-theme/palette.lua").read_text(encoding="utf-8")
        self.assertIn("sakura = {", lua)
        self.assertNotIn("onyx = {", lua)

    def test_partial_build_never_overwrites_the_repository(self):
        with self.assertRaises(SystemExit):
            run("build", "--theme", "sakura")

    def test_unknown_names_are_rejected(self):
        with self.assertRaises(SystemExit):
            run("build", "--target", "emacs")

    def test_invalid_palette_is_a_message_not_a_traceback(self):
        with mock.patch.object(Palette, "load", side_effect=PaletteError("blood.json: missing `title`")):
            code, output = run("build")
        self.assertEqual(code, 1)
        self.assertIn("blood.json: missing `title`", output)


if __name__ == "__main__":
    unittest.main()
