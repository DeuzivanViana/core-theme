"""Command line: list, build and check the generated files."""
import argparse
import sys
from pathlib import Path

from .palette import Palette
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="core_theme", description="Generate every port of Core Theme from palette.json.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="print the theme and target names")
    build = commands.add_parser("build", help="write the generated files")
    build.add_argument("--target", type=names, metavar="NAME[,NAME...]", help="only these targets")
    build.add_argument("--theme", type=names, metavar="NAME[,NAME...]", help="only these themes (needs --out)")
    build.add_argument("--out", type=Path, default=ROOT, help="output folder (default: this repository)")
    commands.add_parser("check", help="fail if a generated file is out of date")
    args = parser.parse_args(argv)

    palette = Palette.load()
    if args.command == "list":
        print("themes: ", ", ".join(palette.themes))
        print("targets:", ", ".join(TARGETS))
        return 0

    if args.command == "check":
        stale = [path for render in TARGETS.values() for path, text in render(palette, list(palette.themes.values())).items()
                 if not (ROOT / path).is_file() or (ROOT / path).read_text(encoding="utf-8") != text]
        for path in stale:
            print(f"out of date: {path}")
        print("Run `python3 -m core_theme build`." if stale else "Every generated file is up to date.")
        return 1 if stale else 0

    if args.theme and args.out.resolve() == ROOT:
        parser.error("--theme needs --out, so a partial build never overwrites the full ports")
    themes = list(pick("theme", args.theme, palette.themes).values())
    for name, render in pick("target", args.target, TARGETS).items():
        files = render(palette, themes)
        for path, text in files.items():
            file = args.out / path
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(text, encoding="utf-8")
        print(f"{name}: {len(files)} file(s)")
    return 0
