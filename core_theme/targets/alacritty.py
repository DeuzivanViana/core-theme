"""Alacritty: one .toml per theme."""
from ..palette import Palette
from ..theme import Theme

NAMES = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")


def config(theme: Theme) -> str:
    c, ansi = theme.color, theme.ansi
    lines = [
        f"# {theme.label} — alacritty",
        "# Usage: copy to ~/.config/alacritty/ and add to alacritty.toml (Alacritty 0.14+):",
        "#   [general]",
        f'#   import = ["~/.config/alacritty/{theme.slug}.toml"]',
        "[colors.primary]",
        f'background = "{c("bg")}"',
        f'foreground = "{c("fg")}"',
        "",
        "[colors.cursor]",
        f'cursor = "{c("gold")}"',
        f'text = "{c("bg")}"',
        "",
        "[colors.selection]",
        f'background = "{c("bg_4")}"',
        'text = "CellForeground"',
        "",
        "[colors.normal]",
        *(f'{name} = "{color}"' for name, color in zip(NAMES, ansi[:8], strict=True)),
        "",
        "[colors.bright]",
        *(f'{name} = "{color}"' for name, color in zip(NAMES, ansi[8:], strict=True)),
    ]
    return "\n".join(lines) + "\n"


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    return {f"ports/alacritty/{t.slug}.toml": config(t) for t in themes}
