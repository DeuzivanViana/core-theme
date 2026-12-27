"""Command line: list, build and check the generated files."""
import argparse
import sys
from pathlib import Path

from .palette import Palette, PaletteError
from .targets import TARGETS

ROOT = Path(__file__).resolve().parent.parent


def names(text: str) -> list[str]:
    return [n.strip().lower() for n in text.split(",") if n.strip()]


def pick(kind: str, wanted: list[str] | None, available: dict) -> dict:
    """The selected entries of `available`, in their original order; all of them by default."""
    if wanted is None:
        return available
    unknown = [n for n in wanted if n not in available]
    if unknown:
        sys.exit(f"Unknown {kind}: {', '.join(unknown)}. Available: {', '.join(available)}")
    return {k: v for k, v in available.items() if k in wanted}


def stale_files(files: dict[str, str], root: Path) -> list[str]:
    """Generated files that are missing or differ from what the palettes produce."""
    return [path for path, text in files.items()
            if not (root / path).is_file() or (root / path).read_text(encoding="utf-8") != text]


def leftover_files(files: dict[str, str], root: Path, slug: str) -> list[str]:
    """Theme files and previews that nothing generates anymore, such as those of a removed theme."""
    found = [*(root / "ports").rglob(f"{slug}*"), *(root / "docs" / "previews").glob("*.svg")]
    paths = {f.relative_to(root).as_posix() for f in found if f.is_file() and f.suffix != ".vsix"}
    return sorted(paths - files.keys())


def list_command(palette: Palette, args: argparse.Namespace) -> int:
    print("themes: ", ", ".join(palette.themes))
    print("targets:", ", ".join(TARGETS))
    return 0


def build_command(palette: Palette, args: argparse.Namespace) -> int:
    themes = list(pick("theme", args.theme, palette.themes).values())
    for name, render in pick("target", args.target, TARGETS).items():
        files = render(palette, themes)
        for path, text in files.items():
            file = args.out / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text, encoding="utf-8")
        print(f"{name}: {len(files)} file(s)")
    return 0


def check_command(palette: Palette, args: argparse.Namespace) -> int:
    themes = list(palette.themes.values())
    files = {path: text for render in TARGETS.values() for path, text in render(palette, themes).items()}
    stale, leftover = stale_files(files, args.root), leftover_files(files, args.root, palette.slug)
    for path in stale:
        print(f"out of date: {path}")
    for path in leftover:
        print(f"leftover: {path}")
    if stale:
        print("Run `python3 -m core_theme build`.")
    if leftover:
        print("Nothing generates the leftover files; delete them.")
    if stale or leftover:
        return 1
    print("Every generated file is up to date.")
    return 0


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="core_theme", description="Generate every port of Core Theme from palettes/.")
    commands = parser.add_subparsers(required=True)

    list_parser = commands.add_parser("list", help="print the theme and target names")
    list_parser.set_defaults(run=list_command)

    build = commands.add_parser("build", help="write the generated files")
    build.add_argument("--target", type=names, metavar="NAME[,NAME...]", help="only these targets")
    build.add_argument("--theme", type=names, metavar="NAME[,NAME...]", help="only these themes (needs --out)")
    build.add_argument("--out", type=Path, default=ROOT, help="output folder (default: this repository)")
    build.set_defaults(run=build_command)

    check = commands.add_parser("check", help="fail if a generated file is out of date or left over")
    check.add_argument("--root", type=Path, default=ROOT, help="folder to check (default: this repository)")
    check.set_defaults(run=check_command)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)
    if args.run is build_command and args.theme and args.out.resolve() == ROOT:
        parser.error("--theme needs --out, so a partial build never overwrites the full ports")
    try:
        palette = Palette.load()
    except PaletteError as error:
        print(f"Invalid palette:\n{error}", file=sys.stderr)
        return 1
    return args.run(palette, args)
