"""VS Code: the extension folder (manifest and one color theme per theme)."""
import json
from pathlib import Path

from ...palette import Palette
from ...theme import Theme
from .tokens import semantic_token_colors, token_colors
from .ui import ui_colors

MANIFEST = Path(__file__).with_name("manifest.json")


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


def manifest(themes: list[Theme]) -> dict:
    """package.json: the static manifest plus the theme count and the list of themes."""
    static = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {
        **static,
        "description": static["description"].format(theme_count=len(themes)),
        "contributes": {"themes": [
            {"label": t.label, "uiTheme": "vs-dark", "path": f"./{theme_path(t)}"} for t in themes
        ]},
    }


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    files = {"package.json": manifest(themes), **{theme_path(t): color_theme(t) for t in themes}}
    return {f"ports/vscode/{path}": json.dumps(data, indent=2, ensure_ascii=False) + "\n"
            for path, data in files.items()}
