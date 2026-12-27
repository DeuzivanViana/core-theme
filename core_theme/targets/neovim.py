"""Neovim: a Lua palette module with the base colors, the roles and every variant."""
from ..palette import BASE, Palette
from ..theme import Theme

LUA_RESERVED = {"and", "break", "do", "else", "elseif", "end", "false", "for", "function", "goto", "if", "in",
                "local", "nil", "not", "or", "repeat", "return", "then", "true", "until", "while"}

GROUPS = ("diagnostic", "git", "ui")


def key(name: str) -> str:
    """Lua table key; reserved words and names with dashes must be written as ["name"]."""
    return f'["{name}"]' if name in LUA_RESERVED or not name.replace("_", "a").isalnum() else name


def syntax_table(syntax: dict, indent: str) -> list[str]:
    return [f'{indent}{key(role)} = {{ color = "{color}", style = "{style}" }},'
            for role, (color, style) in syntax.items()]


def string_table(values: dict, indent: str) -> list[str]:
    return [f'{indent}{key(k)} = "{v}",' for k, v in values.items()]


def module(palette: Palette, variants: list[Theme]) -> str:
    base = palette.base
    lines = [
        "-- GENERATED FILE from palettes/ (single source shared with every other port).",
        "-- To customize, edit palettes/ and run `python3 -m core_theme build`.",
        "local M = {}",
        "",
        "---@class CoreThemeColors",
        "M.colors = {",
        *string_table(base.colors, "  "),
        "}",
        "",
        "-- Roles: which palette color each element uses (same as in VS Code).",
        "M.roles = {",
        "  syntax = {",
        *syntax_table(base.syntax, "    "),
        "  },",
    ]
    for group in GROUPS:
        lines += [f"  {group} = {{", *string_table(base.roles[group], "    "), "  },"]
    lines += [
        "}",
        "",
        "-- Variants: the colors each one replaces in M.colors.",
        "M.variants = {",
    ]
    for theme in variants:
        lines += [f"  {key(theme.key)} = {{", *string_table(theme.overrides, "    "), "  },"]
    lines += [
        "}",
        "",
        "-- Per-variant role overrides and options. A variant listed here uses these syntax roles instead of",
        "-- M.roles.syntax, and `plain = true` means no italics anywhere. The other groups list only the roles",
        "-- that change; merge them over M.roles.",
        "M.variant_meta = {",
    ]
    for theme in variants:
        if theme.roles == base.roles and not theme.plain:
            continue
        lines += [
            f"  {key(theme.key)} = {{",
            f'    label = "{theme.label.removeprefix(palette.name).strip()}",',
            f"    plain = {str(theme.plain).lower()},",
            "    syntax = {",
            *syntax_table(theme.syntax, "      "),
            "    },",
        ]
        for group in GROUPS:
            changed = {k: v for k, v in theme.roles[group].items() if v != base.roles[group].get(k)}
            if changed:
                lines += [f"    {group} = {{", *string_table(changed, "      "), "    },"]
        lines.append("  },")
    return "\n".join([*lines, "}", "", "return M", ""])


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    variants = [t for t in themes if t.key != BASE]
    return {f"ports/neovim/lua/{palette.slug}/palette.lua": module(palette, variants)}
