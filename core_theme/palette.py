"""Load palette.json and resolve it into complete, ready-to-render themes.

Targets only ever see `Palette` and `Theme`, so none of them needs to know how variants inherit.
"""
import json
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

from .color import with_alpha

PALETTE_FILE = Path(__file__).resolve().parent.parent / "palette.json"
BASE = "default"


@dataclass(frozen=True)
class Theme:
    """One theme with every color and role already resolved."""

    key: str                # "default", "black", "ir-frost"
    slug: str               # file name stem: "core-theme", "core-theme-black"
    label: str              # display name: "Core", "Core Black"
    family: str | None      # key of palette.json > families; None for the base theme
    colors: dict            # palette name -> hex
    overrides: dict         # only the colors this variant changes
    roles: dict             # syntax / diagnostic / git / ui -> palette name
    plain: bool = False     # no italics in code
    brackets: tuple = ()    # bracket pair colors, when they differ from the default

    def color(self, name: str) -> str:
        return self.colors[name]

    def alpha(self, name: str, alpha: float) -> str:
        return with_alpha(self.colors[name], alpha)

    def role(self, role: str) -> str:
        """Hex color of a syntax role."""
        return self.colors[self.syntax[role][0]]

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
        """The 16 terminal colors, in ANSI order."""
        names = ("bg_4", "red", "green", "yellow", "blue", "purple", "cyan", "fg",
                 "fg_3", "bright_red", "bright_green", "bright_yellow", "bright_blue",
                 "bright_purple", "bright_cyan", "white")
        return [self.colors[n] for n in names]


class Palette:
    """The parsed palette.json."""

    def __init__(self, data: dict):
        self.data = data
        self.name = data["name"]
        self.slug = data["slug"]
        self.description = data["description"]

    @classmethod
    def load(cls, path: Path = PALETTE_FILE) -> "Palette":
        return cls(json.loads(path.read_text(encoding="utf-8")))

    @cached_property
    def themes(self) -> dict[str, Theme]:
        """Every theme by key, the base one first."""
        base = Theme(BASE, self.slug, self.name, None, self.data["colors"], {}, self.data["roles"])
        return {BASE: base, **{key: self._variant(key, v) for key, v in self.data["variants"].items()}}

    def _variant(self, key: str, variant: dict) -> Theme:
        family = self.data["families"][variant["family"]]
        roles = dict(self.data["roles"])
        for group, changed in self.data["role_sets"].get(family.get("role_set"), {}).items():
            roles[group] = {**roles[group], **changed}
        return Theme(
            key=key,
            slug=f"{self.slug}-{key}",
            label=f"{self.name} {variant['label']}",
            family=variant["family"],
            colors={**self.data["colors"], **variant["colors"]},
            overrides=variant["colors"],
            roles=roles,
            plain=family.get("plain", False),
            brackets=tuple(family.get("brackets", ())),
        )
