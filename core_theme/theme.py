"""The resolved data every target receives: `Family` and `Theme`."""
from dataclasses import dataclass

from .color import with_alpha

# Palette names of the 16 terminal colors, in ANSI order.
ANSI = ("bg_4", "red", "green", "yellow", "blue", "purple", "cyan", "fg",
        "fg_3", "bright_red", "bright_green", "bright_yellow", "bright_blue", "bright_purple", "bright_cyan", "white")


@dataclass(frozen=True)
class Family:
    """A group of themes that share roles and options: one file in palettes/."""

    key: str                    # file name stem: "tinted", "blood"
    title: str                  # section title in docs/PALETTE.md
    description: str            # section text, in Markdown
    preview: str                # name of the preview sheet its themes are drawn on
    plain: bool                 # no italics in code
    brackets: tuple[str, ...]   # bracket pair colors, when they differ from the default
    roles: dict                 # only the roles this family changes


@dataclass(frozen=True)
class Theme:
    """One theme with every color and role already resolved."""

    key: str                # "default", "black", "ir-frost"
    slug: str               # file name stem: "core-theme", "core-theme-black"
    label: str              # display name: "Core", "Core Black"
    family: Family | None   # None for the base theme
    colors: dict            # palette name -> hex
    overrides: dict         # only the colors this theme changes
    roles: dict             # syntax / diagnostic / git / ui -> palette name

    def color(self, name: str) -> str:
        return self.colors[name]

    def alpha(self, name: str, alpha: float) -> str:
        return with_alpha(self.colors[name], alpha)

    def role(self, role: str) -> str:
        """Hex color of a syntax role."""
        return self.colors[self.syntax[role][0]]

    @property
    def plain(self) -> bool:
        return self.family is not None and self.family.plain

    @property
    def brackets(self) -> tuple[str, ...]:
        return self.family.brackets if self.family else ()

    @property
    def syntax(self) -> dict:
        return self.roles["syntax"]

    @property
    def diagnostic(self) -> dict:
        return {k: self.colors[v] for k, v in self.roles["diagnostic"].items()}

    @property
    def git(self) -> dict:
        return {k: self.colors[v] for k, v in self.roles["git"].items()}

    @property
    def accent(self) -> str:
        return self.colors[self.roles["ui"]["accent"]]

    @property
    def accent_hover(self) -> str:
        return self.colors[self.roles["ui"]["accent_hover"]]

    @property
    def ansi(self) -> list[str]:
        return [self.colors[name] for name in ANSI]
