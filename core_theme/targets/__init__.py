"""Registry of output targets.

A target is a function `render(palette, themes) -> {relative path: file content}`. It writes nothing itself.
To support another editor or terminal, add a module here and register its `render` below.
"""
from collections.abc import Callable

from ..palette import Palette
from ..theme import Theme
from . import alacritty, docs, ghostty, kitty, neovim, preview, vscode, wezterm, windows_terminal

Render = Callable[[Palette, list[Theme]], dict[str, str]]

TARGETS: dict[str, Render] = {
    "vscode": vscode.render,
    "neovim": neovim.render,
    "kitty": kitty.render,
    "alacritty": alacritty.render,
    "ghostty": ghostty.render,
    "wezterm": wezterm.render,
    "windows-terminal": windows_terminal.render,
    "docs": docs.render,
    "preview": preview.render,
}
