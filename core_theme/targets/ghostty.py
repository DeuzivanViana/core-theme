"""Ghostty: one extensionless theme file per theme."""
from ..palette import Palette
from ..theme import Theme


def config(theme: Theme) -> str:
    c = theme.color
    lines = [
        f"# {theme.label} — ghostty",
        f"# Usage: copy to ~/.config/ghostty/themes/ and set `theme = {theme.slug}` in the ghostty config",
        f"background = {c('bg')}",
        f"foreground = {c('fg')}",
        f"cursor-color = {c('gold')}",
        f"cursor-text = {c('bg')}",
        f"selection-background = {c('bg_4')}",
        f"selection-foreground = {c('fg')}",
        *(f"palette = {i}={color}" for i, color in enumerate(theme.ansi)),
    ]
    return "\n".join(lines) + "\n"


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    return {f"ports/ghostty/{t.slug}": config(t) for t in themes}
