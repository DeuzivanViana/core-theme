"""Command line: list the themes, build them, and write or check the docs."""
import argparse
import shutil
import sys
from pathlib import Path

from .palette import Palette, PaletteError
from .targets import DOCS, TARGETS, Files
from .theme import Theme

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "target"


def names(text: str) -> list[str]:
    result = [n.strip().lower() for n in text.split(",") if n.strip()]
    if not result:
        raise argparse.ArgumentTypeError("expected at least one name")
    return result


def pick(kind: str, wanted: list[str] | None, available: dict) -> dict:
    """The selected entries of `available`, in their original order; all of them by default."""
    if wanted is None:
        return available
    unknown = [n for n in wanted if n not in available]
    if unknown:
        sys.exit(f"Unknown {kind}: {', '.join(unknown)}. Available: {', '.join(available)}")
    return {k: v for k, v in available.items() if k in wanted}


def select_themes(palette: Palette, themes: list[str] | None, families: list[str] | None) -> list[Theme]:
    """The themes asked for by name or by family, in palette order; all of them by default."""
    if themes is None and families is None:
        return list(palette.themes.values())
    chosen = set(pick("theme", themes or [], palette.themes))
    wanted = pick("family", families or [], {f.key: f for f in palette.families})
    return [t for t in palette.themes.values() if t.key in chosen or (t.family and t.family.key in wanted)]


def write_files(files: Files, root: Path) -> None:
    for path, content in files.items():
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(content.encode() if isinstance(content, str) else content)


def render_docs(palette: Palette) -> dict[str, str]:
    themes = list(palette.themes.values())
    return {path: text for render in DOCS.values() for path, text in render(palette, themes).items()}


def stale_files(files: dict[str, str], root: Path) -> list[str]:
    """Generated files that are missing or differ from what the palettes produce."""
    return [path for path, text in files.items()
            if not (root / path).is_file() or (root / path).read_text(encoding="utf-8") != text]


def leftover_files(files: dict[str, str], root: Path) -> list[str]:
    """Previews that nothing generates anymore, such as the one of a removed family."""
    paths = {f.relative_to(root).as_posix() for f in (root / "docs" / "previews").glob("*.svg")}
    return sorted(paths - files.keys())


def list_command(palette: Palette, args: argparse.Namespace) -> int:
    print(f"themes without a family: {palette.base.key}")
    print("families:")
    for family in palette.families:
        print(f"  {family.key}: {', '.join(t.key for t in palette.themes.values() if t.family is family)}")
    print("targets:", ", ".join(TARGETS))
    return 0


def build_command(palette: Palette, args: argparse.Namespace) -> int:
    themes = select_themes(palette, args.theme, args.family)
    for name, render in pick("target", args.target, TARGETS).items():
        files = render(palette, themes)
        if args.out.resolve() == OUT:   # only our own folder: --out may hold files of the user
            shutil.rmtree(OUT / name, ignore_errors=True)
        write_files(files, args.out)
        print(f"{name}: {len(files)} file(s) in {args.out / name}")
    return 0


def docs_command(palette: Palette, args: argparse.Namespace) -> int:
    files = render_docs(palette)
    write_files(files, args.root)
    print(f"docs: {len(files)} file(s)")
    return 0


def check_command(palette: Palette, args: argparse.Namespace) -> int:
    files = render_docs(palette)
    stale, leftover = stale_files(files, args.root), leftover_files(files, args.root)
    for path in stale:
        print(f"out of date: {path}")
    for path in leftover:
        print(f"leftover: {path}")
    if stale:
        print("Run `python3 -m core_theme docs`.")
    if leftover:
        print("Nothing generates the leftover files; delete them.")
    if stale or leftover:
        return 1
    print("The generated docs are up to date.")
    return 0


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="core_theme", description="Generate Core Theme for each editor.")
    commands = parser.add_subparsers(required=True)

    list_parser = commands.add_parser("list", help="print the theme, family and target names")
    list_parser.set_defaults(run=list_command)

    build = commands.add_parser("build", help="generate the themes: all of them, some families or single themes")
    build.add_argument("--theme", type=names, metavar="NAME[,NAME...]", help="only these themes")
    build.add_argument("--family", type=names, metavar="NAME[,NAME...]", help="only the themes of these families")
    build.add_argument("--target", type=names, metavar="NAME[,NAME...]", help="only these editors and terminals")
    build.add_argument("--out", type=Path, default=OUT, help="output folder (default: target/)")
    build.set_defaults(run=build_command)

    docs = commands.add_parser("docs", help="write the palette reference and the previews in docs/")
    docs.set_defaults(run=docs_command)

    check = commands.add_parser("check", help="fail if docs/ is out of date")
    check.set_defaults(run=check_command)

    for command in (docs, check):
        command.add_argument("--root", type=Path, default=ROOT, help="folder that has docs/ (default: this repository)")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = create_parser().parse_args(argv)
    try:
        palette = Palette.load()
    except PaletteError as error:
        print(f"Invalid palette:\n{error}", file=sys.stderr)
        return 1
    return args.run(palette, args)
