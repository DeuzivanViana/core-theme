"""Windows Terminal: one color scheme object per theme.

Usage: paste the object into the "schemes" array of settings.json, then set "colorScheme" in a profile.
"""
import json

from ..palette import Palette
from ..theme import Theme

NAMES = ("black", "red", "green", "yellow", "blue", "purple", "cyan", "white")


def scheme(theme: Theme) -> dict:
    result = {
        "name": theme.label,
        "background": theme.color("bg"),
        "foreground": theme.color("fg"),
        "cursorColor": theme.color("gold"),
        "selectionBackground": theme.color("bg_4"),
    }
    for i, name in enumerate(NAMES):
        result[name] = theme.ansi[i]
        result[f"bright{name.capitalize()}"] = theme.ansi[i + 8]
    return result


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    return {f"ports/windows-terminal/{t.slug}.json": json.dumps(scheme(t), indent=2) + "\n" for t in themes}
