"""VS Code: a complete extension folder, ready to package or to copy into the extensions folder."""
import json
from pathlib import Path

from ...palette import Palette
from ...theme import Theme
from .tokens import semantic_token_colors, token_colors
from .ui import ui_colors

MANIFEST = Path(__file__).with_name("manifest.json")
EXTENSION = Path(__file__).with_name("extension")
ROOT = Path(__file__).resolve().parents[3]

# Files the extension ships as they are.
STATIC = {
    "README.md": EXTENSION / "README.md",
    "icon.png": EXTENSION / "icon.png",
    "CHANGELOG.md": ROOT / "CHANGELOG.md",
    "LICENSE": ROOT / "LICENSE",
}


def remove_italics(theme: dict) -> None:
    """Drop every italic from code (tokens and semantic tokens); bold and underline stay.
    Markdown *italic* text keeps its italic, since there it is the content itself."""
    for token in theme["tokenColors"]:
        style = token["settings"].get("fontStyle", "")
        if "italic" in style and not any("markup.italic" in scope for scope in token["scope"]):
            token["settings"]["fontStyle"] = " ".join(w for w in style.split() if w != "italic")
    for value in theme["semanticTokenColors"].values():
        if isinstance(value, dict) and value.get("italic"):
            value["italic"] = False


def bracket_colors(theme: Theme) -> dict[str, str]:
    """Bracket pair colors: three colors, repeated once."""
    colors = {}
    for i, name in enumerate(theme.brackets, 1):
        colors[f"editorBracketHighlight.foreground{i}"] = theme.color(name)
        colors[f"editorBracketHighlight.foreground{i + 3}"] = theme.color(name)
        colors[f"editorBracketPairGuide.activeBackground{i}"] = theme.alpha(name, 0.5)
    return colors


def color_theme(theme: Theme) -> dict:
    result = {
        "$schema": "vscode://schemas/color-theme",
        "name": theme.label,
        "type": "dark",
        "semanticHighlighting": True,
        "colors": {**ui_colors(theme), **bracket_colors(theme)},
        "tokenColors": token_colors(theme),
        "semanticTokenColors": semantic_token_colors(theme),
    }
    if theme.plain:
        remove_italics(result)
    return result


def theme_path(theme: Theme) -> str:
    return f"themes/{theme.slug}.json"


def description(palette: Palette, themes: list[Theme], full: str) -> str:
    """The marketplace text, or the list of themes when only some of them were built."""
    if len(themes) == len(palette.themes):
        return full.format(theme_count=len(themes))
    return f"Dark themes: {', '.join(t.label for t in themes)}."


def manifest(palette: Palette, themes: list[Theme]) -> dict:
    """package.json: the static manifest plus the description and the list of themes."""
    static = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {
        **static,
        "description": description(palette, themes, static["description"]),
        "contributes": {"themes": [
            {"label": t.label, "uiTheme": "vs-dark", "path": f"./{theme_path(t)}"} for t in themes
        ]},
    }


def render(palette: Palette, themes: list[Theme]) -> dict[str, str | bytes]:
    data = {"package.json": manifest(palette, themes), **{theme_path(t): color_theme(t) for t in themes}}
    files = {path: json.dumps(content, indent=2, ensure_ascii=False) + "\n" for path, content in data.items()}
    static = {path: source.read_bytes() for path, source in STATIC.items()}
    return {f"vscode/{path}": content for path, content in {**files, **static}.items()}
