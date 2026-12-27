"""WezTerm: one Lua color table per theme."""
from ..palette import Palette
from ..theme import Theme


def config(theme: Theme) -> str:
    c, ansi = theme.color, theme.ansi

    def table(colors: list[str]) -> str:
        return "{ " + ", ".join(f'"{color}"' for color in colors) + " }"

    lines = [
        f"-- {theme.label} — wezterm",
        "-- Usage: copy next to your wezterm.lua and set:",
        f'--   config.colors = dofile(wezterm.config_dir .. "/{theme.slug}.lua")',
        "return {",
        f'  background = "{c("bg")}",',
        f'  foreground = "{c("fg")}",',
        f'  cursor_bg = "{c("gold")}",',
        f'  cursor_fg = "{c("bg")}",',
        f'  cursor_border = "{c("gold")}",',
        f'  selection_bg = "{c("bg_4")}",',
        f'  selection_fg = "{c("fg")}",',
        f"  ansi = {table(ansi[:8])},",
        f"  brights = {table(ansi[8:])},",
        "}",
    ]
    return "\n".join(lines) + "\n"


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    return {f"ports/wezterm/{t.slug}.lua": config(t) for t in themes}
