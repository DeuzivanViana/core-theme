"""kitty: one .conf per theme."""
from ..palette import Palette
from ..theme import Theme


def config(theme: Theme) -> str:
    c = theme.color
    lines = [
        f"# {theme.label} — kitty",
        f"# Usage: copy to ~/.config/kitty/ and add `include {theme.slug}.conf` to kitty.conf",
        f"background {c('bg')}",
        f"foreground {c('fg')}",
        f"cursor {c('gold')}",
        f"cursor_text_color {c('bg')}",
        f"selection_background {c('bg_4')}",
        f"selection_foreground {c('fg')}",
        f"url_color {c('teal')}",
        f"active_border_color {c('teal')}",
        f"inactive_border_color {c('bg_3')}",
        f"active_tab_background {c('bg')}",
        f"active_tab_foreground {c('teal')}",
        f"inactive_tab_background {c('bg')}",
        f"inactive_tab_foreground {c('fg_3')}",
        f"tab_bar_background {c('bg')}",
        *(f"color{i} {color}" for i, color in enumerate(theme.ansi)),
    ]
    return "\n".join(lines) + "\n"


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    return {f"ports/kitty/{t.slug}.conf": config(t) for t in themes}
