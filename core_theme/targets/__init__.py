"""Registry of everything the generator can render.

A target is a function `render(palette, themes) -> {relative path: file content}`. It writes nothing itself.
To support another editor or terminal, add a module here and register its `render` in `TARGETS`; its paths start with
the name it is registered under.
"""
from collections.abc import Callable

from ..palette import Palette
from ..theme import Theme
from . import alacritty, docs, ghostty, kitty, neovim, preview, vscode, wezterm, windows_terminal

Files = dict[str, str | bytes]
Render = Callable[[Palette, list[Theme]], Files]

# Built on demand into target/, which is not committed.
TARGETS: dict[str, Render] = {
    "vscode": vscode.render,
    "neovim": neovim.render,
    "kitty": kitty.render,
    "alacritty": alacritty.render,
    "ghostty": ghostty.render,
    "wezterm": wezterm.render,
    "windows-terminal": windows_terminal.render,
}

# Committed, because the README shows them.
DOCS: dict[str, Render] = {
    "docs": docs.render,
    "preview": preview.render,
}
